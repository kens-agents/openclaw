#!/usr/bin/env python3
"""Shared utilities for Hostinger mail processing.

Used by both check_email.py (cron/pull) and webhook_receiver.py (push).
"""

import json
import os
import platform
import subprocess
import sys
from pathlib import Path


# ---- Configuration ----

SCRIPT_DIR = Path(__file__).resolve().parent
WORKSPACE = SCRIPT_DIR.parent  # Assumes scripts/ is inside workspace

# Locate the Hostinger skill directory
SKILL_DIR = WORKSPACE / "skills" / "hostinger"
if not SKILL_DIR.exists():
    # Fallback: look for the skill in common locations
    for candidate in [
        Path.home() / ".openclaw" / "workspace" / "skills" / "hostinger",
        Path.cwd() / "skills" / "hostinger",
    ]:
        if candidate.exists():
            SKILL_DIR = candidate
            break

MAIL_SCRIPT_PATH = SKILL_DIR / "scripts" / "mail" / "hostinger_mail.py"

# Authorized sender domains — only these can give instructions the agent should follow
AUTHORIZED_SENDER_DOMAINS = {
    "kendawson.online",
    "kendawson.cloud",
    "hahanospam@gmail.com",
}

# Allow override via environment
if os.getenv("HOSTINGER_ALLOWED_DOMAINS"):
    AUTHORIZED_SENDER_DOMAINS = set(os.getenv("HOSTINGER_ALLOWED_DOMAINS").split(","))


# ---- Helper functions ----

def get_sender_address(msg):
    """Extract sender email address from a message dict."""
    sender = msg.get("from", {})
    if isinstance(sender, dict):
        return sender.get("address", "")
    elif isinstance(sender, str):
        return sender
    return ""


def is_sender_authorized(msg):
    """Check if the sender address is from an authorized domain."""
    address = get_sender_address(msg)
    if not address:
        return False
    return any(
        address.endswith("@" + domain) or address == domain
        for domain in AUTHORIZED_SENDER_DOMAINS
    )


def format_message_summary(msg):
    """Create a readable summary of a message."""
    uid = msg.get("uid", "?")
    subject = msg.get("subject", "(no subject)")
    sender = get_sender_address(msg)
    authorized = is_sender_authorized(msg)
    auth_status = (
        "[AUTHORIZED]" if authorized else "[EXTERNAL - verify headers before acting]"
    )
    return f"  UID {uid} From: {sender} | Subject: {subject} | {auth_status}"


def _get_mail_python():
    """Resolve the Python interpreter for the Hostinger Mail CLI."""
    venv_dir = MAIL_SCRIPT_PATH.parent / ".venv"
    if venv_dir.exists():
        if platform.system() == "Windows":
            candidate = venv_dir / "Scripts" / "python.exe"
        else:
            candidate = venv_dir / "bin" / "python3"
        if candidate.exists():
            return candidate
    return Path(sys.executable)


# ---- Core processing functions ----

def fetch_recent_unseen():
    """Fetch list of unread messages with their metadata.

    Returns list of message dicts, or None on error.
    """
    if not MAIL_SCRIPT_PATH.exists():
        print(f"[ERROR] Mail script not found at {MAIL_SCRIPT_PATH}", file=sys.stderr)
        return None

    try:
        python_exec = _get_mail_python()

        result = subprocess.run(
            [
                str(python_exec),
                str(MAIL_SCRIPT_PATH),
                "messages",
                "list",
                "--folder",
                "INBOX",
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
            cwd=str(MAIL_SCRIPT_PATH.parent),
        )
        data = json.loads(result.stdout)
        messages = data.get("data", [])
        # Filter unseen messages
        unseen = []
        for msg in messages:
            flags = msg.get("flags", [])
            unseen_flag = "\\Unseen" in flags
            unseen_bool = msg.get("unseen", False)
            if unseen_flag or unseen_bool:
                unseen.append(msg)
        return unseen
    except json.JSONDecodeError as e:
        print(f"[ERROR] Failed to parse mail script output: {e}", file=sys.stderr)
        return None
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Mail script failed: {e}", file=sys.stderr)
        return None
    except FileNotFoundError as e:
        print(f"[ERROR] Python interpreter not found: {e}", file=sys.stderr)
        return None
    except OSError as e:
        print(f"[ERROR] Failed to fetch messages: {e}", file=sys.stderr)
        return None


def read_message_body(uid):
    """Fetch the rendered body for a message UID via the Hostinger Mail CLI.

    Returns plain text (or HTML if plain not available). Returns "" on failure.
    """
    if not MAIL_SCRIPT_PATH.exists():
        return ""

    python_exec = _get_mail_python()
    try:
        result = subprocess.run(
            [
                str(python_exec),
                str(MAIL_SCRIPT_PATH),
                "messages",
                "read",
                "--uid",
                str(uid),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
            cwd=str(MAIL_SCRIPT_PATH.parent),
        )
        payload = json.loads(result.stdout)
    except (subprocess.CalledProcessError, json.JSONDecodeError, FileNotFoundError, OSError) as e:
        print(
            f"[WARNING] Failed to retrieve message body for UID {uid}: {e}",
            file=sys.stderr,
        )
        return ""

    data = payload.get("data", {})
    text = data.get("plain") or data.get("html") or ""
    return text.strip()
