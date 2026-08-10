#!/usr/bin/env python3
"""SCP a file to/from the Hostinger shared server via pexpect."""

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


def _run_scp(scp_args):
    """Spawn an SCP session with password prompt handling."""
    try:
        import pexpect
    except ImportError:
        print("ERROR: pexpect not installed. Run: pip install pexpect", file=sys.stderr)
        sys.exit(1)

    password = get_password()
    child = pexpect.spawn(
        "scp",
        [
            "-P",
            str(PORT),
            "-o",
            "StrictHostKeyChecking=no",
            "-o",
            "UserKnownHostsFile=/dev/null",
            "-o",
            "LogLevel=ERROR",
        ]
        + scp_args,
        encoding="utf-8",
    )
    try:
        child.expect("password:")
        child.sendline(password)
        child.expect(pexpect.EOF)
    except pexpect.TIMEOUT:
        print(f"ERROR: SCP timed out connecting to {HOST}:{PORT}", file=sys.stderr)
        child.close()
        sys.exit(1)
    except pexpect.EOF:
        print("ERROR: SCP connection closed unexpectedly", file=sys.stderr)
        child.close()
        sys.exit(1)
    child.close()


def scp_to_local(remote_path, local_path):
    """Copy a file from the Hostinger server to local."""
    _run_scp([f"{USER}@{HOST}:{remote_path}", local_path])


def scp_to_remote(local_path, remote_path):
    """Copy a file from local to the Hostinger server."""
    _run_scp([local_path, f"{USER}@{HOST}:{remote_path}"])


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("to", "from"):
        print("Usage: scp_hostinger.py to <local> <remote>", file=sys.stderr)
        print("       scp_hostinger.py from <remote> <local>", file=sys.stderr)
        print("       Requires: pass (GPG keyring), pexpect", file=sys.stderr)
        sys.exit(1)
    if sys.argv[1] == "to":
        scp_to_remote(sys.argv[2], sys.argv[3])
    else:
        scp_to_local(sys.argv[2], sys.argv[3])
