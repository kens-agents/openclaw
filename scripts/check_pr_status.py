#!/usr/bin/env python3
"""Check PR status changes for monitored PRs and report deltas.

By default monitors keithvassallomt/openclaw-nextcloud PRs #15 and #16.
All defaults can be overridden via CLI flags for generic use on any repo/PRs.
"""

import argparse
import json
import os
import subprocess
import sys

WORKSPACE = os.path.dirname(os.path.abspath(__file__))
STATE_DIR = os.path.join(WORKSPACE, ".state")
DEFAULT_STATE_FILE = os.path.join(STATE_DIR, "pr_status.json")

DEFAULT_REPO = "keithvassallomt/openclaw-nextcloud"
DEFAULT_PR_NUMBERS = [15, 16]


def fetch_pr_statuses(repo, pr_numbers):
    """Fetch statuses for *all* PRs in the repo (including closed/merged).

    The GitHub REST API returns only open PRs by default. We must pass
    state=all so that merged/closed transitions are visible.
    """
    # ?state=all is essential — without it closed/merged PRs return []
    endpoint = f"repos/{repo}/pulls?state=all"
    cmd = [
        "gh",
        "api",
        endpoint,
        "--paginate",
        "--jq",
        ".[] | {number: .number, state: .state}",
    ]
    try:
        output = subprocess.run(cmd, capture_output=True, text=True, check=True)
        statuses = {}
        for line in output.stdout.strip().splitlines():
            if not line:
                continue
            data = json.loads(line)
            num = data["number"]
            if num in pr_numbers:
                statuses[num] = data["state"]
        return statuses
    except subprocess.CalledProcessError as e:
        print(f"Error fetching PRs from {repo}: {e.stderr}", file=sys.stderr)
        return None  # None signals "API error", distinct from empty result
    except json.JSONDecodeError as e:
        print(f"Error parsing PR data from {repo}: {e}", file=sys.stderr)
        return None


def load_previous(state_file):
    if not os.path.exists(state_file):
        return {}
    try:
        with open(state_file) as f:
            return json.load(f)
    except Exception:
        return {}


def save_current(statuses, state_file):
    os.makedirs(os.path.dirname(state_file), exist_ok=True)
    with open(state_file, "w") as f:
        json.dump(statuses, f, indent=2)


def main():
    parser = argparse.ArgumentParser(
        description="Monitor PR status changes and report deltas.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Examples:\n"
        "  python3 check_pr_status.py\n"
        "  python3 check_pr_status.py --repo owner/repo --pr 1,2,3\n"
        "  python3 check_pr_status.py --repo owner/repo --pr 1,2,3 --state-file /tmp/mystate.json",
    )
    parser.add_argument(
        "--repo",
        default=DEFAULT_REPO,
        help=f'GitHub repo in "owner/name" format (default: {DEFAULT_REPO})',
    )
    parser.add_argument(
        "--pr",
        default=",".join(str(n) for n in DEFAULT_PR_NUMBERS),
        help="Comma-separated PR numbers to monitor (default: %(default)s)",
    )
    parser.add_argument(
        "--state-file",
        default=DEFAULT_STATE_FILE,
        help=f"Path to save/load state JSON (default: {DEFAULT_STATE_FILE})",
    )
    parser.add_argument(
        "--debug", action="store_true", help="Print debug info to stderr"
    )
    args = parser.parse_args()

    pr_numbers = [int(n) for n in args.pr.split(",") if n.strip()]
    current = fetch_pr_statuses(args.repo, pr_numbers)

    if args.debug:
        print(f"DEBUG: repo={args.repo}", file=sys.stderr)
        print(f"DEBUG: pr_numbers={pr_numbers}", file=sys.stderr)
        print(f"DEBUG: state_file={args.state_file}", file=sys.stderr)
        print(f"DEBUG: current={current}", file=sys.stderr)

    # None means the API call itself failed (auth, network, repo not found, etc.)
    if current is None:
        sys.exit(1)

    previous = load_previous(args.state_file)
    if args.debug:
        print(f"DEBUG: previous={previous}", file=sys.stderr)

    changed = []
    for num in pr_numbers:
        prev_state = previous.get(str(num))
        curr_state = current.get(num)
        if prev_state is not None and curr_state != prev_state:
            changed.append((num, prev_state, curr_state))

    save_current(current, args.state_file)

    if changed:
        msg = "PR status change detected: "
        parts = []
        for num, prev, curr in changed:
            parts.append(f"PR#{num}: {prev} -> {curr}")
        msg += "; ".join(parts)
        print(msg)
    # else: no output (no changes)


if __name__ == "__main__":
    main()
