#!/usr/bin/env python3
"""
archive_cleanups.py — Archive resolved/old entries from .learnings/
to memory/archives/ following self-improving-agent conventions.

Behavior:
  1. Read .learnings/LEARNINGS.md, ERRORS.md, FEATURE_REQUESTS.md.
  2. Find entries with status: resolved / wont_fix / promoted, or older than
     the configured cutoff days.
  3. Move them to memory/archives/YYYY-MM/<file>-archive-YYYY-MM-DD.md.
  4. Keep the same markdown format in archives.
  5. Append structured JSONL log entry.

Usage:
  python3 archive_cleanups.py                  # archive resolved entries > 90 days
  python3 archive_cleanups.py --days 30        # custom cutoff
  python3 archive_cleanups.py --dry-run        # preview only
"""

import argparse
import json
import os
import re
from datetime import UTC, datetime, timedelta

WORKSPACE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEARNINGS_DIR = os.path.join(WORKSPACE, ".learnings")
ARCHIVES_DIR = os.path.join(WORKSPACE, "memory", "archives")
LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
ARCHIVE_LOG = os.path.join(LOGS_DIR, "archive_cleanups.jsonl")

FILES = ["LEARNINGS.md", "ERRORS.md", "FEATURE_REQUESTS.md"]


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


ID_PATTERNS = {
    "LEARNINGS.md": re.compile(r"^##\s*\[(LRN-\d{8}-\d{3})\]"),
    "ERRORS.md": re.compile(r"^##\s*\[(ERR-\d{8}-\d{3})\]"),
    "FEATURE_REQUESTS.md": re.compile(r"^##\s*\[(FEAT-\d{8}-\d{3})\]"),
}


def log_event(event, **kw):
    """Append a JSONL log entry."""
    os.makedirs(LOGS_DIR, exist_ok=True)
    record = {"ts": datetime.now(UTC).isoformat(), "event": event}
    record.update(kw)
    with open(ARCHIVE_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def parse_entries(filepath):
    """Split a learnings file into a list of entry dicts."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    entries = []
    filename = os.path.basename(filepath)
    pattern = ID_PATTERNS.get(filename)
    if not pattern:
        return []

    # Split on entry headers
    parts = re.split(r"(?=##\s*\[[A-Z]{2,4}-\d{8}-\d{3}\])", content)
    for part in parts:
        m = pattern.match(part)
        if not m:
            continue
        entry_id = m.group(1)

        status = "pending"
        status_match = re.search(r"\*\*Status\*\*:\s*(\w+)", part)
        if status_match:
            status = status_match.group(1).strip()

        logged = None
        logged_match = re.search(r"\*\*Logged\*\*:\s*([\d\-T:.Z]+)", part)
        if logged_match:
            try:
                logged = datetime.fromisoformat(
                    logged_match.group(1).replace("Z", "+00:00")
                )
                # If the datetime is naive (no timezone info), assume UTC
                if logged.tzinfo is None:
                    logged = logged.replace(tzinfo=UTC)
            except ValueError:
                pass

        entries.append(
            {"id": entry_id, "status": status, "logged": logged, "raw": part}
        )

    return entries


def should_archive(entry, cutoff_date):
    """Return True if entry is resolved/wont_fix/promoted or older than cutoff."""
    if entry["status"] in {"resolved", "wont_fix", "promoted"}:
        return True
    if entry["logged"] and entry["logged"] < cutoff_date:
        return True
    return False


def archive_entries(content, entries, source_file, archive_dir, dry_run=False):
    """Move listed entries from content into an archive file."""
    os.makedirs(archive_dir, exist_ok=True)
    archive_file = os.path.join(
        archive_dir,
        f"{source_file.replace('.md', '')}-archive-{datetime.now().strftime('%Y-%m-%d')}.md",
    )

    archived_raw = []
    remaining_content = content

    for entry in entries:
        header = f"## [{entry['id']}]"
        start = remaining_content.find(header)
        if start == -1:
            continue

        end = remaining_content.find("\n## [", start + len(header))
        if end == -1:
            end = len(remaining_content)

        entry_text = remaining_content[start:end]
        archived_raw.append(entry_text)
        remaining_content = remaining_content[:start] + remaining_content[end:]

    if dry_run:
        return remaining_content, archived_raw

    if archived_raw:
        # Append to archive file (create if needed)
        archive_header = (
            f"# Archive for {source_file} — {datetime.now().strftime('%Y-%m-%d')}\n\n"
        )
        if not os.path.exists(archive_file):
            with open(archive_file, "w", encoding="utf-8") as f:
                f.write(archive_header)

        with open(archive_file, "a", encoding="utf-8") as f:
            f.write("".join(archived_raw))

    return remaining_content, archived_raw


def main():
    ensure_learnings_files()

    parser = argparse.ArgumentParser(
        description="Archive resolved/old .learnings entries"
    )
    parser.add_argument(
        "--days", type=int, default=90, help="Cutoff in days for pending entries"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview only, no writes"
    )
    args = parser.parse_args()

    cutoff_date = datetime.now(UTC) - timedelta(days=args.days)
    log_event(
        "archive_start",
        dry_run=args.dry_run,
        days=args.days,
        cutoff=cutoff_date.isoformat(),
    )

    total_archived = 0

    for filename in FILES:
        filepath = os.path.join(LEARNINGS_DIR, filename)
        if not os.path.exists(filepath):
            continue

        with open(filepath, encoding="utf-8") as f:
            content = f.read()

        entries = parse_entries(filepath)
        to_archive = [e for e in entries if should_archive(e, cutoff_date)]

        if not to_archive:
            continue

        print(f"{filename}: {len(to_archive)} entry(ies) to archive")

        remaining, archived_raw = archive_entries(
            content, to_archive, filename, ARCHIVES_DIR, dry_run=args.dry_run
        )

        if args.dry_run:
            print(f"[dry-run] Would archive {len(to_archive)} entries from {filename}")
            continue

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(remaining)

        total_archived += len(to_archive)
        log_event(
            "archived",
            source=filename,
            count=len(to_archive),
            archive_dir=ARCHIVES_DIR,
        )

    if args.dry_run:
        print(
            f"[dry-run] Would archive {sum(len(parse_entries(os.path.join(LEARNINGS_DIR, f))) for f in FILES)} total entries"
        )
        log_event("dry_run_complete")
    else:
        print(f"Archived {total_archived} entry(ies) total.")
        log_event("archive_complete", total_archived=total_archived)


if __name__ == "__main__":
    main()
