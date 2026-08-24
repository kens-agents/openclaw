#!/usr/bin/env python3
"""
ftv_check.py — Check Internet Archive is_dark status for shows in 4 playlists.

Rules (per Ken's instructions, 2026-08-23):
  - One API check every 2 minutes (max 30/hour combined).
  - Max 3 attempts per show on network failures, then log is_dark=null and move on.
  - If several shows fail consecutively (server down / IP blocked), STOP and alert.
  - {"result": true}  -> dark   -> is_dark=true
    {"error": "..."}  -> live   -> is_dark=false
    anything else after retries -> is_dark=null
  - Only results.json is modified; playlists are read-only.
  - Timestamps are Eastern Daylight Time (America/New_York).
  - Resume-safe: skips (playlist, identifier) pairs already in results.json.
  - Duplicate identifiers across playlists: first occurrence tested, repeats
    skipped and noted in duplicates.log.
"""

import fcntl
import json
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

WORK = Path(__file__).resolve().parent
NC_CLI = str(Path.home() / ".openclaw/workspace/skills/@keithvassallomt/openclaw-nextcloud/scripts/nextcloud.js")
NC_DIR = "/Dev/Projects/FTV check"
PLAYLISTS = ["freetv.json", "ftv-british.json", "ftv-holidays.json", "ftv-movies.json"]

ET = ZoneInfo("America/New_York")
UA = {"User-Agent": "FTV-dark-checker/1.0 (personal archive maintenance)"}
SLEEP_BETWEEN = 120      # seconds between show checks
RETRY_DELAY = 20         # seconds between retry attempts within one show
MAX_ATTEMPTS = 3
CONSECUTIVE_FAIL_LIMIT = 5


def nc(args):
    out = subprocess.run(["node", NC_CLI] + args, capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        raise RuntimeError(f"nextcloud CLI failed: {out.stderr.strip()}")
    return json.loads(out.stdout)


def upload_results():
    """Best-effort upload. Local results.json is authoritative; never fatal."""
    for attempt in range(1, 6):
        try:
            nc(["files", "upload", "--path", f"{NC_DIR}/results.json",
                "--content-file", str(WORK / "results.json")])
            return True
        except Exception as e:
            wait = min(300, 30 * attempt)
            print(f"upload attempt {attempt} failed ({str(e).splitlines()[0][:120]}); "
                  f"retrying in {wait}s", flush=True)
            time.sleep(wait)
    print("WARNING: upload failed 5x this cycle — continuing with local copy; "
          "will retry on next entry.", flush=True)
    return False


def load_results():
    data = json.loads((WORK / "results.json").read_text())
    return data.setdefault("results", [])


def save_results(results):
    (WORK / "results.json").write_text(json.dumps({"results": results}, indent=2) + "\n")
    upload_results()


def check_is_dark(identifier):
    """Returns True (dark), False (live), or None (failed after retries)."""
    url = f"https://archive.org/metadata/{urllib.parse.quote(identifier, safe='')}/is_dark"
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
            if isinstance(data, dict):
                if data.get("result") is True:
                    return True
                if data.get("error"):
                    return False
            # Unexpected payload — treat as a failure and retry
        except Exception as e:
            print(f"  attempt {attempt} error: {e}", flush=True)
        if attempt < MAX_ATTEMPTS:
            time.sleep(RETRY_DELAY)
    return None


def main():
    results = load_results()
    done = {(r.get("playlist"), r.get("identifier")) for r in results}
    print(f"Resuming: {len(done)} checks already logged.", flush=True)

    seen_ids = {}          # identifier -> playlist where it was first tested
    dupes = []
    consecutive_failures = 0

    for playlist in PLAYLISTS:
        shows = json.loads((WORK / playlist).read_text())["shows"]
        pending = [s for s in shows if (playlist, s["identifier"]) not in done]
        print(f"[{playlist}] {len(shows)} shows, {len(pending)} remaining.", flush=True)

        for i, show in enumerate(pending):
            ident = show["identifier"]

            # Duplicate detection across all playlists
            if ident in seen_ids:
                msg = f"duplicate identifier '{ident}' in {playlist} (first seen in {seen_ids[ident]}) — skipped"
                print(msg, flush=True)
                dupes.append(msg)
                with open(WORK / "duplicates.log", "a") as df:
                    df.write(datetime.now(ET).isoformat() + " " + msg + "\n")
                continue
            seen_ids[ident] = playlist

            status = check_is_dark(ident)

            if status is None:
                consecutive_failures += 1
            else:
                consecutive_failures = 0

            entry = {
                "timestamp": datetime.now(ET).isoformat(timespec="milliseconds"),
                "identifier": ident,
                "playlist": playlist,
                "is_dark": status,
            }
            results.append(entry)
            save_results(results)
            print(f"  [{i+1}/{len(pending)}] {ident}: is_dark={status}", flush=True)

            if consecutive_failures >= CONSECUTIVE_FAIL_LIMIT:
                print(f"ABORT: {consecutive_failures} consecutive shows failed all "
                      f"{MAX_ATTEMPTS} attempts — server appears unreachable or blocking us.",
                      flush=True)
                sys.exit(2)

            if i < len(pending) - 1 or playlist != PLAYLISTS[-1]:
                time.sleep(SLEEP_BETWEEN)

    print(f"DONE. Total results: {len(results)}. Duplicates found: {len(dupes)}", flush=True)


if __name__ == "__main__":
    # Single-instance guard
    lock_file = open(WORK / ".ftv_check.lock", "w")
    try:
        fcntl.flock(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("Another ftv_check instance is already running — exiting.", flush=True)
        sys.exit(3)
    main()
