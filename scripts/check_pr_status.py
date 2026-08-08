#!/usr/bin/env python3
import os
import json
import subprocess
import sys

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(WORKSPACE, '.state')
STATE_FILE = os.path.join(STATE_DIR, 'pr_status.json')
REPO = 'keithvassallomt/openclaw-nextcloud'
PR_NUMBERS = [15, 16]  # the PRs we care about

def fetch_pr_statuses():
    # Use gh with the currently logged-in account (should be kens-agents)
    cmd = ['gh', 'api', f'repos/{REPO}/pulls', '--paginate', '--jq', '.[] | {number: .number, state: .state}']
    try:
        output = subprocess.run(cmd, capture_output=True, text=True, check=True)
        statuses = {}
        for line in output.stdout.strip().splitlines():
            if not line:
                continue
            data = json.loads(line)
            num = data['number']
            if num in PR_NUMBERS:
                statuses[num] = data['state']
        return statuses
    except subprocess.CalledProcessError as e:
        print(f"Error fetching PRs: {e.stderr}", file=sys.stderr)
        return {}

def load_previous():
    if not os.path.exists(STATE_FILE):
        return {}
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return {}

def save_current(statuses):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(STATE_FILE, 'w') as f:
        json.dump(statuses, f, indent=2)

def main():
    current = fetch_pr_statuses()
    print(f"DEBUG: current={current}", file=sys.stderr)
    if not current:
        print("DEBUG: no current data", file=sys.stderr)
        sys.exit(0)
    previous = load_previous()
    print(f"DEBUG: previous={previous}", file=sys.stderr)
    changed = []
    for num in PR_NUMBERS:
        prev_state = previous.get(str(num))
        curr_state = current.get(num)
        if prev_state is not None and curr_state != prev_state:
            changed.append((num, prev_state, curr_state))
    save_current(current)
    if changed:
        msg = "PR status change detected: "
        parts = []
        for num, prev, curr in changed:
            parts.append(f"PR#{num}: {prev} -> {curr}")
        msg += "; ".join(parts)
        print(msg)
    # else: no output

if __name__ == '__main__':
    main()