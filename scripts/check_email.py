#!/usr/bin/env python3
import os
import json
import subprocess
import sys

# Script is in workspace/scripts/, so workspace is two levels up
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
STATE_DIR = os.path.join(WORKSPACE, '.state')
STATE_FILE = os.path.join(STATE_DIR, 'email_state.json')
SCRIPT_PATH = os.path.join(WORKSPACE, 'scripts', 'hostinger', 'email-api', 'hostinger_mail.py')

def fetch_unseen_count():
    if not os.path.exists(SCRIPT_PATH):
        return None
    try:
        # Use the venv Python where hostinger_mail_api is installed
        venv_python = os.path.join(os.path.dirname(SCRIPT_PATH), '.venv', 'bin', 'python3')
        result = subprocess.run(
            [venv_python, SCRIPT_PATH, 'messages', 'list', '--folder', 'INBOX'],
            capture_output=True, text=True, check=True
        )
        data = json.loads(result.stdout)
        unseen = 0
        for msg in data.get('data', []):
            flags = msg.get('flags', [])
            if '\\Unseen' in flags:
                unseen += 1
        return unseen
    except Exception:
        return None

def load_previous():
    if not os.path.exists(STATE_FILE):
        return {}
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return {}

def save_current(state):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def main():
    unseen = fetch_unseen_count()
    if unseen is None:
        sys.exit(1)
    previous = load_previous()
    prev_unseen = previous.get('unseen_count', 0)
    if unseen > prev_unseen:
        msg = f"New email(s) detected in INBOX: {unseen} total unseen (was {prev_unseen})."
        print(msg)
    save_current({'unseen_count': unseen})

if __name__ == '__main__':
    main()