#!/usr/bin/env python3
"""
openclaw_backup.py — back up OpenClaw agent state to a removable drive.

Design (iter 2):
  - Manifest-driven: a JSON file lists exactly what to back up.
  - Auto-discovers a backup drive under /media/ken/ (override with --drive).
  - Archives sources into a timestamped .tar.gz.
  - Sources flagged "gpg": true are GPG-encrypted before archiving, so the
    archive never contains cleartext secrets (openclaw.json holds real tokens
    on disk). Uses the same GPG keyring as `pass`.
  - Copies the archive (and a copy of this script + manifest) to
    <drive>/<dest_subdir>/.
  - Rotates by free space: if the copy would not fit, deletes the oldest
    archive(s) on the drive first.
  - Writes an atomic manifest of what was done; emits a JSON audit line to
    stderr for logging.
  - DESTRUCTIVE by nature (deletes oldest archives to free space). Defaults to
    --dry-run unless you explicitly pass --run.

Usage:
  python3 openclaw_backup.py                 # dry-run (safe, no writes)
  python3 openclaw_backup.py --run           # actually archive + copy
  python3 openclaw_backup.py --run --drive MyDrive
  python3 openclaw_backup.py --manifest /path/to/manifest.json

Requires: tar, gpg (for gpg:true sources). The backup drive must be mounted
under /media/ken/ (or use --drive to name it).
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import UTC, datetime

MEDIA_ROOT = "/media/ken"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MANIFEST = os.path.join(SCRIPT_DIR, "backup-manifest.json")
DEFAULT_LOG_FILE = os.path.join(SCRIPT_DIR, "backup_log.jsonl")
ACTOR = "openclaw-agent"  # generic; old iter used a hardcoded "john"
DEFAULT_GPG_RECIPIENT = "30CB52BC72FB61632EE227785C0CF94F171CA81D"  # Ken's Agents key


def audit(event, log_file=None, **kw):
    """Write audit record to stderr and optionally append to log file."""
    rec = {"actor": ACTOR, "event": event, "ts": datetime.now(UTC).isoformat()}
    rec.update(kw)
    # Always write to stderr for immediate visibility
    print(json.dumps(rec), file=sys.stderr)
    # Also append to log file if specified
    if log_file:
        try:
            with open(log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
        except Exception as e:
            print(f"WARN: failed to write to log file {log_file}: {e}", file=sys.stderr)


def load_manifest(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def discover_drive(override):
    """Return the chosen drive name, or None if none available."""
    if override:
        return override
    try:
        entries = [
            e
            for e in os.listdir(MEDIA_ROOT)
            if os.path.ismount(os.path.join(MEDIA_ROOT, e))
        ]
    except FileNotFoundError:
        entries = []
    if not entries:
        return None
    if len(entries) == 1:
        return entries[0]
    # Multiple — require explicit choice
    print(f"Multiple drives found under {MEDIA_ROOT}: {entries}", file=sys.stderr)
    print("Pass --drive <name> to choose one.", file=sys.stderr)
    return None


def gpg_encrypt(src, dst, recipient):
    """Encrypt src -> dst using GPG to the given recipient key fingerprint."""
    cmd = ["gpg", "--yes", "--output", dst, "--encrypt", "--recipient", recipient, src]
    subprocess.run(cmd, check=True)


def build_archive(
    sources, staging_dir, dry_run, gpg_recipient, excludes=None, log_file=None
):
    """Stage sources (GPG-encrypting gpg:true ones) then tar.gz them.
    `excludes` is an optional list of glob patterns passed to tar --exclude.
    Returns path to the archive, or None in dry-run (no file written)."""
    if excludes is None:
        excludes = []
    staged = []
    for s in sources:
        p = s["path"]
        if not os.path.exists(p):
            audit("source_missing", log_file=log_file, path=p)
            print(f"WARN: source missing, skipping: {p}", file=sys.stderr)
            continue
        if s.get("gpg"):
            # Encrypt FIRST, staging at a clean path that mirrors the original
            # (e.g. staging/home/ken/.openclaw/openclaw.json.gpg) so the archive
            # path is clean rather than a random temp dir.
            rel = os.path.relpath(p, "/")
            enc = os.path.join(staging_dir, rel + ".gpg")
            os.makedirs(os.path.dirname(enc), exist_ok=True)
            if dry_run:
                print(f"[dry-run] would GPG-encrypt {p} -> {enc}", file=sys.stderr)
            else:
                gpg_encrypt(p, enc, gpg_recipient)
                staged.append(enc)
        else:
            staged.append(p)

    if dry_run:
        return None
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    archive = os.path.join(staging_dir, f"openclaw-backup-{ts}.tar.gz")
    # staged paths are either real source paths (absolute, under /) or
    # staged encrypted paths (absolute, under staging_dir). Tar each from its
    # own root so archive paths are clean.
    cmd = ["tar", "-czf", archive]
    for pat in excludes:
        cmd += ["--exclude", pat]
    for x in staged:
        if x.startswith(staging_dir):
            cmd += ["-C", staging_dir, os.path.relpath(x, staging_dir)]
        else:
            cmd += ["-C", "/", os.path.relpath(x, "/")]
    subprocess.run(cmd, check=True)
    return archive


def rotate_for_space(dest_dir, needed_bytes, dry_run, log_file=None):
    """Delete oldest archives in dest_dir until `needed_bytes` would fit."""
    arcs = sorted(
        (
            f
            for f in os.listdir(dest_dir)
            if f.startswith("openclaw-backup-") and f.endswith(".tar.gz")
        ),
    )
    freed = 0
    for a in arcs:
        if needed_bytes <= 0:
            break
        ap = os.path.join(dest_dir, a)
        sz = os.path.getsize(ap)
        if dry_run:
            print(
                f"[dry-run] would delete old archive to free space: {a} ({sz} bytes)",
                file=sys.stderr,
            )
        else:
            os.remove(ap)
            audit("rotate_delete", log_file=log_file, archive=a, bytes=sz)
        needed_bytes -= sz
        freed += sz
    return freed


def main():
    ap = argparse.ArgumentParser(
        description="OpenClaw agent backup to removable drive."
    )
    ap.add_argument("--manifest", default=DEFAULT_MANIFEST)
    ap.add_argument("--drive", default=None, help="Drive name under /media/ken/")
    ap.add_argument(
        "--run",
        dest="run",
        action="store_true",
        help="Actually perform the backup (default is --dry-run).",
    )
    ap.add_argument(
        "--log-file",
        default=DEFAULT_LOG_FILE,
        help=f"Log file path (default: {DEFAULT_LOG_FILE}). Pass 'none' to disable file logging.",
    )
    args = ap.parse_args()
    dry_run = not args.run
    log_file = None if args.log_file == "none" else args.log_file

    manifest = load_manifest(args.manifest)
    dest_subdir = manifest.get("dest_subdir", "openclaw-backups")
    sources = manifest.get("sources", [])
    excludes = manifest.get("exclude", [])
    gpg_recipient = manifest.get("gpg_recipient", DEFAULT_GPG_RECIPIENT)

    # Log backup start
    audit("backup_start", log_file=log_file, manifest=args.manifest, dry_run=dry_run)

    drive = discover_drive(args.drive)
    if not drive:
        audit("no_drive", log_file=log_file, media_root=MEDIA_ROOT)
        print(
            f"ERROR: no backup drive found under {MEDIA_ROOT}. Mount one or pass --drive.",
            file=sys.stderr,
        )
        sys.exit(1)

    drive_path = os.path.join(MEDIA_ROOT, drive)
    dest_dir = os.path.join(drive_path, dest_subdir)
    if dry_run:
        print(f"[dry-run] would use drive '{drive}' -> {dest_dir}", file=sys.stderr)
    else:
        os.makedirs(dest_dir, exist_ok=True)

    with tempfile.TemporaryDirectory() as staging:
        archive = build_archive(
            sources, staging, dry_run, gpg_recipient, excludes, log_file=log_file
        )

        if dry_run:
            audit(
                "dry_run_complete", log_file=log_file, drive=drive, sources=len(sources)
            )
            print(
                "\nDRY-RUN complete. No files written. Re-run with --run to execute.",
                file=sys.stderr,
            )
            return

        # Need space check + rotation
        avail = shutil.disk_usage(dest_dir).free
        need = os.path.getsize(archive)
        if need > avail:
            rotate_for_space(dest_dir, need - avail, dry_run=False, log_file=log_file)
            avail = shutil.disk_usage(dest_dir).free
        if need > avail:
            audit("insufficient_space", log_file=log_file, need=need, avail=avail)
            print("ERROR: not enough space even after rotation.", file=sys.stderr)
            sys.exit(1)

        # Copy archive
        dest_archive = os.path.join(dest_dir, os.path.basename(archive))
        shutil.copy2(archive, dest_archive)
        # Copy script + manifest for self-contained drive
        shutil.copy2(os.path.abspath(__file__), dest_dir)
        shutil.copy2(args.manifest, dest_dir)

        audit(
            "backup_complete",
            log_file=log_file,
            drive=drive,
            dest=dest_archive,
            bytes=need,
            sources=len(sources),
        )
        print(f"OK: backed up to {dest_archive}", file=sys.stderr)


if __name__ == "__main__":
    main()
