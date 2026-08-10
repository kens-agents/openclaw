#!/usr/bin/env python3
"""
memory/promote_scan.py — scan daily memory logs for durable facts worth
promoting into MEMORY.md. REPORT-ONLY: it never edits MEMORY.md.

How it works:
  1. Read MEMORY.md (the durable source of truth).
  2. Read every file in workspace/memory/*.md (the daily logs).
  3. For each candidate "durable signal" found in a daily log that is NOT
     already reflected in MEMORY.md, emit a promotion candidate with the
     source file + line context.
  4. Print a concise report. Exit 0 always (report, don't act).

Durable signals detected (heuristic — keyword anchored, low false-positive):
  - "VERIFIED" / "confirmed" facts about external state (repos, protection, etc.)
  - workflow rules ("NEVER", "always", "canonical", "standard")
  - config changes ("changed", "set to", "enabled", "disabled", "added")
  - gotchas / errors worth remembering ("gotcha", "ERR-", "LEARNINGS")

It deliberately does NOT promote:
  - pure chronology ("backed up at 15:41", "then did X")
  - things already present in MEMORY.md (matched by a stable key)
  - entries already marked promoted (see PROMOTED marker below)

PROMOTED marker: if a daily-log line already contains the token
  [promoted]
then it is skipped (assumed already folded into MEMORY.md).

Usage:
  python3 scripts/memory/promote_scan.py            # report to stdout
  python3 scripts/memory/promote_scan.py --json      # machine-readable
"""

import json
import os
import re
import sys
from datetime import datetime, timedelta

WORKSPACE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MEMORY_MD = os.path.join(WORKSPACE, "MEMORY.md")
MEMORY_DIR = os.path.join(WORKSPACE, "memory")
LEARNINGS_DIR = os.path.join(WORKSPACE, ".learnings")
LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
SCAN_LOG = os.path.join(LOGS_DIR, "scan-log.jsonl")


def ensure_learnings_files():
    """Ensure .learnings/ directory and required files exist."""
    os.makedirs(LEARNINGS_DIR, exist_ok=True)

    files = {
        "LEARNINGS.md": "# Learnings\n\nCorrections, insights, and knowledge gaps captured during development.\n\n**Categories**: correction | insight | knowledge_gap | best_practice\n\n---\n",
        "ERRORS.md": "# Errors\n\nCommand failures and integration errors.\n\n---\n",
        "FEATURE_REQUESTS.md": "# Feature Requests\n\nCapabilities requested by the user.\n\n---\n",
    }

    for name, default_content in files.items():
        path = os.path.join(LEARNINGS_DIR, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(default_content)


# Only scan daily logs from the last N days. Older logs were already folded
# into MEMORY.md during their own sessions; re-scanning them forever is noise.
LOOKBACK_DAYS = 7


def parse_date_from_filename(fn: str):
    """Accept either YYYY-MM-DD.md or YYYY-MM-DD-HHMM.md / YYYY-MM-DD-HHMM-N.md."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})", fn)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%Y-%m-%d")
    except ValueError:
        return None


# (label, regex) — a fact is a "durable candidate" if it matches any of these
# AND is not already present in MEMORY.md (by a stable key).
DURABLE_PATTERNS = [
    ("verified_fact", re.compile(r"\b(VERIFIED|confirmed|verified)\b", re.I)),
    (
        "rule",
        re.compile(
            r"\b(NEVER|always|canonical|standard|must|do NOT|don't|discipline)\b", re.I
        ),
    ),
    (
        "config_change",
        re.compile(
            r"\b(changed|set to|enabled|disabled|added|removed|switched|updated to)\b",
            re.I,
        ),
    ),
    ("gotcha", re.compile(r"\b(gotcha|ERR-\d|LEARNINGS|LRN-|trap|pitfall)\b", re.I)),
    ("decision", re.compile(r"\b(decided|decision|we agreed|rule:)\b", re.I)),
]


# Stable keys: a short normalized phrase from the line, used to check if the
# fact is ALREADY in MEMORY.md (so we don't re-report it).
def stable_key(line: str) -> str:
    # lowercase, strip punctuation, keep alnum + spaces, collapse ws
    s = re.sub(r"[^a-z0-9 ]", " ", line.lower())
    s = re.sub(r"\s+", " ", s).strip()
    return s


def already_in_memory(key: str, memory_text: str) -> bool:
    # crude but effective: if a meaningful 4-word substring of the key exists
    # in MEMORY.md, treat as already captured.
    words = key.split()
    if len(words) < 4:
        return key in memory_text.lower()
    for i in range(len(words) - 3):
        phrase = " ".join(words[i : i + 4])
        if phrase in memory_text.lower():
            return True
    return False


# Strong "identity" nouns: if a candidate shares one of these with MEMORY.md,
# it is very likely ALREADY captured (different phrasing, same fact).
IDENTITY_NOUNS = [
    "himalaya",
    "kens-agents",
    "github",
    "nextcloud",
    "hook",
    "openclaw",
    "branch",
    "protection",
    "fork",
    "deck",
    "hostinger",
    "gpg",
    "memory",
    "model",
    "tools.profile",
    "imap",
    "smtp",
    "token",
]


def likely_captured(line: str, memory_text: str) -> bool:
    low = line.lower()
    for noun in IDENTITY_NOUNS:
        if noun in low and noun in memory_text.lower():
            return True
    return False


# Lines that are NOT durable notes (skip to cut false positives):
SKIP_PATTERNS = [
    re.compile(r"pre-compaction memory flush", re.I),
    re.compile(
        r"^\s*(user|assistant|agent|system|human):", re.I
    ),  # chat transcript roles
    re.compile(r"continue from the current state", re.I),
    re.compile(r"the previous attempt did not produce", re.I),
]

# A line is a real "documentation-style" note if it looks structured:
# starts with '-', '#', '*', '>', digits, or '**' (a heading/bullet), OR it is a
# 'key: value' style fact. Free prose (chat) is excluded.
DOC_STYLE = re.compile(r"^\s*([-*#>]|\d+[.)]|\*\*|[A-Z][A-Za-z ]+:)")


def is_doc_style(line: str) -> bool:
    s = line.strip()
    if DOC_STYLE.match(s):
        return True
    # also accept 'Word Word: value' fact lines
    if re.match(r"^[A-Z][A-Za-z0-9 ]{2,40}:\s", s):
        return True
    return False


def write_scan_log(count, likely, error=None):
    """Append one JSON line to scan-log.jsonl (lightweight run trail)."""
    os.makedirs(LOGS_DIR, exist_ok=True)
    entry = {
        "ts": datetime.now().isoformat(timespec="seconds"),
        "candidates": count,
        "likely_captured": likely,
        "status": "error" if error else "ok",
    }
    if error:
        entry["error"] = str(error)[:200]
    try:
        with open(SCAN_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception:
        pass  # logging must never break the scan


def main():
    ensure_learnings_files()

    as_json = "--json" in sys.argv
    if not os.path.isfile(MEMORY_MD):
        msg = "MEMORY.md not found at " + MEMORY_MD
        print(msg, file=sys.stderr)
        write_scan_log(0, 0, error=msg)
        sys.exit(1)
    memory_text = open(MEMORY_MD, encoding="utf-8").read()

    candidates = []
    cutoff = datetime.now() - timedelta(days=LOOKBACK_DAYS)
    if os.path.isdir(MEMORY_DIR):
        for fn in sorted(os.listdir(MEMORY_DIR)):
            if not fn.endswith(".md"):
                continue
            fdate = parse_date_from_filename(fn)
            if fdate is None or fdate < cutoff:
                continue  # skip old logs (already folded into MEMORY.md in their session)
            path = os.path.join(MEMORY_DIR, fn)
            with open(path, encoding="utf-8") as f:
                for lineno, raw in enumerate(f, 1):
                    line = raw.rstrip("\n")
                    if not line.strip():
                        continue
                    if "[promoted]" in line:
                        continue
                    if any(p.search(line) for p in SKIP_PATTERNS):
                        continue
                    # only consider documentation-style lines, not chat prose
                    if not is_doc_style(line):
                        continue
                    matched_labels = [
                        lbl for lbl, pat in DURABLE_PATTERNS if pat.search(line)
                    ]
                    if not matched_labels:
                        continue
                    key = stable_key(line)
                    if already_in_memory(key, memory_text):
                        continue
                    cand = {
                        "file": fn,
                        "line": lineno,
                        "labels": matched_labels,
                        "text": line.strip()[:200],
                    }
                    if likely_captured(line, memory_text):
                        cand["likely_captured"] = True
                    candidates.append(cand)

    if as_json:
        print(
            json.dumps({"candidates": candidates, "count": len(candidates)}, indent=2)
        )
        write_scan_log(
            len(candidates), sum(1 for c in candidates if c.get("likely_captured"))
        )
        return

    if not candidates:
        print(
            "No promotion candidates found. MEMORY.md appears up to date with daily logs."
        )
        write_scan_log(0, 0)
        return
    print(f"=== Memory promotion scan: {len(candidates)} candidate(s) ===\n")
    print("(lines marked [likely already in MEMORY.md] share a key noun with it —")
    print(" likely a paraphrase of an existing rule; review before promoting)\n")
    for c in candidates:
        tag = " [likely already in MEMORY.md]" if c.get("likely_captured") else ""
        print(f"[{c['file']}:{c['line']}] ({', '.join(c['labels'])}){tag}")
        print(f"   {c['text']}")
        print()
    print(
        "Review above. To promote, fold the fact into MEMORY.md, then add '[promoted]'"
    )
    print("to the daily-log line so it won't be re-reported.")
    write_scan_log(
        len(candidates), sum(1 for c in candidates if c.get("likely_captured"))
    )


if __name__ == "__main__":
    main()
