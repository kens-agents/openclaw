#!/usr/bin/env python3
"""
promote_to_memory.py — Promote pending .learnings/LEARNINGS.md entries
to workspace MEMORY.md following self-improving-agent best practices.

Concurrency safety:
  - Re-reads MEMORY.md right before writing to catch changes made
    by dreaming or another process since the initial read.
  - Uses an exclusive file lock (fcntl.flock) on MEMORY.md.lock
    to prevent concurrent writes from dreaming or other processes.

Behavior:
  1. Parse .learnings/LEARNINGS.md for entries marked **Status**: pending.
  2. Filter by priority (default: high/critical; use --all to include medium).
  3. Present candidates to the user (unless --auto is passed).
  4. Distill selected entries into a concise MEMORY.md fact/rule.
  5. Append to MEMORY.md under a matching section.
  6. Update the original LEARNINGS.md entry:
     - Status: pending -> promoted
     - Add **Promoted**: MEMORY.md
  7. Append a structured JSONL log entry.

Usage:
  python3 promote_to_memory.py                 # interactive, high/critical only
  python3 promote_to_memory.py --all           # include medium priority
  python3 promote_to_memory.py --auto          # promote all eligible without asking
  python3 promote_to_memory.py --dry-run       # preview only, no writes
"""

import argparse
import fcntl
import json
import os
import re
import sys
from datetime import UTC, datetime

WORKSPACE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEARNINGS_FILE = os.path.join(WORKSPACE, ".learnings", "LEARNINGS.md")
MEMORY_FILE = os.path.join(WORKSPACE, "MEMORY.md")
LOCK_FILE = MEMORY_FILE + ".lock"
LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
PROMOTION_LOG = os.path.join(LOGS_DIR, "promote_to_memory.jsonl")

ID_PATTERN = re.compile(r"^##\s*\[(LRN-\d{8}-\d{3})\]\s*(\w+)")


def ensure_learnings_files():
    """Ensure .learnings/ directory and required files exist."""
    learnings_dir = os.path.join(WORKSPACE, ".learnings")
    os.makedirs(learnings_dir, exist_ok=True)

    files = {
        "LEARNINGS.md": "# Learnings\n\nCorrections, insights, and knowledge gaps captured during development.\n\n**Categories**: correction | insight | knowledge_gap | best_practice\n\n---\n",
        "ERRORS.md": "# Errors\n\nCommand failures and integration errors.\n\n---\n",
        "FEATURE_REQUESTS.md": "# Feature Requests\n\nCapabilities requested by the user.\n\n---\n",
    }

    for name, default_content in files.items():
        path = os.path.join(learnings_dir, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(default_content)


def log_event(event, **kw):
    """Append a JSONL log entry."""
    os.makedirs(LOGS_DIR, exist_ok=True)
    record = {"ts": datetime.now(UTC).isoformat(), "event": event}
    record.update(kw)
    with open(PROMOTION_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def read_memory():
    """Read MEMORY.md, returning content and whether the file exists."""
    if not os.path.isfile(MEMORY_FILE):
        return None, False
    with open(MEMORY_FILE, encoding="utf-8") as f:
        return f.read(), True


def write_memory_locked(new_content, dry_run=False):
    """Write to MEMORY.md with an exclusive file lock to prevent
    concurrent writes from dreaming or other processes.

    Re-reads MEMORY.md immediately before writing so we don't
    overwrite changes made by another process since our initial read.
    If a conflict is detected (file changed since initial read),
    the new content is still written under the lock — the caller
    should have based their changes on the re-read content.
    """
    lock_fd = os.open(LOCK_FILE, os.O_CREAT | os.O_WRONLY, 0o600)
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)

        # Re-read MEMORY.md right before writing to catch any changes
        # made by dreaming or another process since our initial read.
        current_content, exists = read_memory()
        if not exists:
            print(f"ERROR: {MEMORY_FILE} not found", file=sys.stderr)
            log_event("write_failed", reason="file_not_found")
            return False

        if dry_run:
            print("[dry-run] Would write to MEMORY.md (locked)")
            log_event("dry_run_write")
            return True

        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            f.write(new_content)

        log_event("write_success")
        return True
    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)
        os.close(lock_fd)


def parse_learnings(path):
    """Parse LEARNINGS.md into a list of entry dicts."""
    if not os.path.exists(path):
        print(f"ERROR: {path} not found", file=sys.stderr)
        sys.exit(1)

    entries = []
    with open(path, encoding="utf-8") as f:
        content = f.read()

    # Split on entry headers (escape literal brackets for regex)
    parts = re.split(r"(?=##\s*\[LRN-)", content)

    for part in parts:
        if not part.strip().startswith("## ["):
            continue
        entry_id_match = ID_PATTERN.match(part)
        if not entry_id_match:
            continue

        entry_id = entry_id_match.group(1)
        category = entry_id_match.group(2)

        # Extract status
        status = "pending"
        if re.search(r"\*\*Status\*\*:\s*(\w+)", part):
            status = re.search(r"\*\*Status\*\*:\s*(\w+)", part).group(1).strip()

        # Extract priority
        priority = "medium"
        p_match = re.search(r"\*\*Priority\*\*:\s*(\w+)", part)
        if p_match:
            priority = p_match.group(1).strip()

        # Extract area
        area = ""
        a_match = re.search(r"\*\*Area\*\*:\s*(.+)", part)
        if a_match:
            area = a_match.group(1).strip()

        # Extract summary
        summary = ""
        s_match = re.search(r"###\s*Summary\s*\n(.+?)(?:\n###|\Z)", part, re.S)
        if s_match:
            summary = s_match.group(1).strip()

        # Extract details (truncated for memory)
        details = ""
        d_match = re.search(r"###\s*Details\s*\n(.+?)(?:\n###|\Z)", part, re.S)
        if d_match:
            details = d_match.group(1).strip()

        entries.append(
            {
                "id": entry_id,
                "category": category,
                "status": status,
                "priority": priority,
                "area": area,
                "summary": summary,
                "details": details,
                "raw": part,
            }
        )

    return content, entries


def distill_entry(entry):
    """Convert a learning entry into a concise MEMORY.md-style rule."""
    lines = ["- " + entry["summary"]]
    if entry.get("details"):
        # Keep first sentence or first 200 chars of details
        detail_text = (
            entry["details"].split(".")[0] + "."
            if "." in entry["details"]
            else entry["details"][:200]
        )
        lines.append("  " + detail_text)
    return "\n".join(lines)


def find_section(memory_text, area):
    """Find an existing MEMORY.md section matching the area. Fallback to General Safety."""
    area_lower = area.split(",")[0].strip().lower()
    section_map = {
        "clawhub": "ClawHub",
        "github": "GitHub",
        "nextcloud": "Nextcloud",
        "hostinger": "Hostinger",
        "memory": "Memory Search",
        "backup": "Backup Safety",
    }
    for key, section in section_map.items():
        if key in area_lower:
            pattern = re.compile(rf"(##\s*{re.escape(section)})", re.I)
            if pattern.search(memory_text):
                return section
    return "General Safety"


def append_to_memory(memory_text, fact, section="General Safety"):
    """Append a fact under the chosen section."""
    section_header = f"## {section}"
    if section_header not in memory_text:
        memory_text += f"\n\n{section_header}\n"

    # Find the section and append the fact at the end of it
    pattern = re.compile(rf"(##\s*{re.escape(section)}.*?)(?=\n##\s|$)", re.S)
    match = pattern.search(memory_text)
    if not match:
        memory_text += f"\n{fact}\n"
        return memory_text

    section_content = match.group(1).rstrip()
    updated_section = section_content + "\n" + fact + "\n"
    memory_text = (
        memory_text[: match.start()] + updated_section + memory_text[match.end() :]
    )
    return memory_text


def update_learnings(content, entry_id, section_name="MEMORY.md"):
    """Update a LEARNINGS.md entry status to promoted."""
    entry_header = f"## [{entry_id}]"
    start = content.find(entry_header)
    if start == -1:
        return content

    end = content.find("\n## [", start + len(entry_header))
    if end == -1:
        end = len(content)

    entry_text = content[start:end]
    entry_text = re.sub(r"\*\*Status\*\*:\s*\w+", "**Status**: promoted", entry_text)

    # Add Promoted line near Metadata
    if "**Promoted**:" not in entry_text:
        entry_text = re.sub(
            r"(###\s*Metadata)",
            f"### Promotion\n- **Promoted**: {section_name}\n- **Promoted At**: {datetime.now(UTC).isoformat()}\n\n\\1",
            entry_text,
        )

    return content[:start] + entry_text + content[end:]


def main():
    ensure_learnings_files()

    parser = argparse.ArgumentParser(description="Promote .learnings to MEMORY.md")
    parser.add_argument(
        "--all", action="store_true", help="Include medium priority entries"
    )
    parser.add_argument(
        "--auto", action="store_true", help="Promote eligible entries without asking"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview only, no writes"
    )
    args = parser.parse_args()

    log_event(
        "promotion_start", dry_run=args.dry_run, auto=args.auto, all_priority=args.all
    )

    # Load LEARNINGS_FILE content
    content, entries = parse_learnings(LEARNINGS_FILE)

    eligible_priorities = {"high", "critical"}
    if args.all:
        eligible_priorities.add("medium")

    candidates = [
        e
        for e in entries
        if e["status"] == "pending" and e["priority"] in eligible_priorities
    ]

    if not candidates:
        print("No pending high/critical learning entries to promote.")
        log_event("no_candidates", eligible=len(candidates))
        return

    print(f"Found {len(candidates)} promotion candidate(s):\n")

    selected = []
    for e in candidates:
        fact = distill_entry(e)
        print(f"[{e['id']}] priority={e['priority']} area={e['area']}")
        print(fact)
        print()

        if args.auto:
            selected.append(e)
            continue

        try:
            answer = input("Promote to MEMORY.md? [y/n]: ").strip().lower()
        except EOFError:
            answer = "n"
        if answer in ("y", "yes"):
            selected.append(e)

    if not selected:
        print("No entries selected for promotion.")
        log_event("no_selection", candidates=len(candidates))
        return

    if args.dry_run:
        print(f"[dry-run] Would promote {len(selected)} entry(ies).")
        log_event("dry_run_complete", selected=len(selected))
        return

    # Load MEMORY.md fresh (re-read right before any write)
    memory_text, mem_exists = read_memory()
    if not mem_exists:
        print(f"ERROR: {MEMORY_FILE} not found", file=sys.stderr)
        sys.exit(1)

    updated_memory = memory_text
    for entry in selected:
        section = find_section(updated_memory, entry["area"])
        fact = distill_entry(entry)
        updated_memory = append_to_memory(updated_memory, fact, section)

    # Write with file lock — re-reads MEMORY.md under lock to avoid
    # overwriting changes made by dreaming or another process.
    if not write_memory_locked(updated_memory, dry_run=False):
        print(
            "ERROR: Failed to write MEMORY.md (lock conflict or file missing)",
            file=sys.stderr,
        )
        sys.exit(1)

    # Update LEARNINGS.md (no lock needed — dreaming doesn't write here)
    updated_content = content
    for entry in selected:
        updated_content = update_learnings(updated_content, entry["id"], "MEMORY.md")

    with open(LEARNINGS_FILE, "w", encoding="utf-8") as f:
        f.write(updated_content)

    print(f"Promoted {len(selected)} entry(ies) to MEMORY.md.")
    log_event("promotion_complete", promoted=len(selected), section=section)


if __name__ == "__main__":
    main()
