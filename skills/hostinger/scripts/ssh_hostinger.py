#!/usr/bin/env python3
"""Run a command on the Hostinger shared server via pexpect SSH."""

import subprocess
import sys

HOST = "212.85.28.142"
PORT = 65002
USER = "u910342463"


def get_password():
    """Read SSH password from pass. Fails with clear error if GPG/pass unavailable."""
    try:
        result = subprocess.run(
            ["pass", "show", "hostinger-ssh-pass"],
            capture_output=True,
            text=True,
            check=True,
        )
        token = result.stdout.strip()
        if not token:
            print("ERROR: pass entry 'hostinger-ssh-pass' is empty", file=sys.stderr)
            sys.exit(1)
        return token
    except FileNotFoundError:
        print(
            "ERROR: 'pass' is not installed. Install pass + GPG keyring (see TOOLS.md).",
            file=sys.stderr,
        )
        sys.exit(1)
    except subprocess.CalledProcessError:
        print("ERROR: Could not read 'hostinger-ssh-pass' from pass.", file=sys.stderr)
        print(
            "       GPG keyring may be locked. Run: pass show hostinger-ssh-pass",
            file=sys.stderr,
        )
        sys.exit(1)


def run(cmd):
    """Execute a command on the Hostinger server via SSH."""
    try:
        import pexpect
    except ImportError:
        print("ERROR: pexpect not installed. Run: pip install pexpect", file=sys.stderr)
        sys.exit(1)

    password = get_password()
    child = pexpect.spawn(
        "ssh",
        [
            "-p",
            str(PORT),
            "-o",
            "StrictHostKeyChecking=no",
            "-o",
            "UserKnownHostsFile=/dev/null",
            "-o",
            "LogLevel=ERROR",
            f"{USER}@{HOST}",
            cmd,
        ],
        encoding="utf-8",
    )
    try:
        child.expect("password:")
        child.sendline(password)
        child.expect(pexpect.EOF)
        output = child.before
        if output:
            print(output)
    except pexpect.TIMEOUT:
        print(f"ERROR: SSH timed out connecting to {HOST}:{PORT}", file=sys.stderr)
        child.close()
        sys.exit(1)
    except pexpect.EOF:
        print("ERROR: SSH connection closed unexpectedly", file=sys.stderr)
        child.close()
        sys.exit(1)
    child.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ssh_hostinger.py <command>", file=sys.stderr)
        print(
            "       Requires: pass (GPG keyring), pexpect, --site <known-domain>",
            file=sys.stderr,
        )
        sys.exit(1)
    run(sys.argv[1])
