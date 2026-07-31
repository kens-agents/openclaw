#!/usr/bin/env python3
"""Run a command on the Hostinger shared server via pexpect SSH."""
import subprocess
import sys
import pexpect

HOST = "212.85.28.142"
PORT = 65002
USER = "u910342463"

def get_password():
    return subprocess.check_output(["pass", "show", "hostinger-ssh-pass"], text=True).strip()

def run(cmd):
    password = get_password()
    child = pexpect.spawn(
        "ssh",
        [
            "-p", str(PORT),
            "-o", "StrictHostKeyChecking=no",
            "-o", "UserKnownHostsFile=/dev/null",
            "-o", "LogLevel=ERROR",
            f"{USER}@{HOST}",
            cmd,
        ],
        encoding="utf-8",
    )
    child.expect("password:")
    child.sendline(password)
    child.expect(pexpect.EOF)
    output = child.before
    if output:
        print(output)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: ssh_hostinger.py <command>", file=sys.stderr)
        sys.exit(1)
    run(sys.argv[1])
