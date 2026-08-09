#!/usr/bin/env python3
"""SCP a file to/from the Hostinger shared server via pexpect."""
import subprocess
import sys
import pexpect

HOST = "212.85.28.142"
PORT = 65002
USER = "u910342463"


def get_password():
    return subprocess.check_output(["pass", "show", "hostinger-ssh-pass"], text=True).strip()


def scp_to_local(remote_path, local_path):
    password = get_password()
    child = pexpect.spawn(
        "scp",
        [
            "-P", str(PORT),
            "-o", "StrictHostKeyChecking=no",
            "-o", "UserKnownHostsFile=/dev/null",
            "-o", "LogLevel=ERROR",
            f"{USER}@{HOST}:{remote_path}",
            local_path,
        ],
        encoding="utf-8",
    )
    child.expect("password:")
    child.sendline(password)
    child.expect(pexpect.EOF)


def scp_to_remote(local_path, remote_path):
    password = get_password()
    child = pexpect.spawn(
        "scp",
        [
            "-P", str(PORT),
            "-o", "StrictHostKeyChecking=no",
            "-o", "UserKnownHostsFile=/dev/null",
            "-o", "LogLevel=ERROR",
            local_path,
            f"{USER}@{HOST}:{remote_path}",
        ],
        encoding="utf-8",
    )
    child.expect("password:")
    child.sendline(password)
    child.expect(pexpect.EOF)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("to", "from"):
        print("Usage: scp_hostinger.py to <local> <remote>", file=sys.stderr)
        print("       scp_hostinger.py from <remote> <local>", file=sys.stderr)
        sys.exit(1)
    if sys.argv[1] == "to":
        scp_to_remote(sys.argv[2], sys.argv[3])
    else:
        scp_to_local(sys.argv[2], sys.argv[3])
