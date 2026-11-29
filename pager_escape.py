#!/usr/bin/env python3
# pager-escape demo: get a real shell back out of a more/vim pager
# usage: pager_escape.py <host> <port> <user> [--key KEY] [--password PASS] [-- cmd args]
import argparse
import pexpect
import sys


def run(host, port, user, key=None, password=None, rcmd="id"):
    sshcmd = ["ssh", "-p", str(port),
              "-o", "StrictHostKeyChecking=no",
              "-o", "UserKnownHostsFile=/dev/null",
              "-o", "LogLevel=ERROR"]
    if key:
        sshcmd += ["-i", key]
    if password:
        sshcmd = ["sshpass", "-p", password] + sshcmd
    sshcmd.append(f"{user}@{host}")

    # tiny pty on purpose: the pager has to overflow or it never shows --More--
    c = pexpect.spawn("/bin/bash", ["-c"] + [" ".join(sshcmd)], dimensions=(3, 200), timeout=40)
    c.logfile_read = sys.stdout.buffer
    c.expect(["--More--", pexpect.TIMEOUT])
    c.send("v")          # more -> vim
    c.expect([":", r"~", pexpect.TIMEOUT], timeout=15)
    c.send(":set shell=/bin/sh\r")
    c.expect([":", pexpect.TIMEOUT], timeout=10)
    c.send(":sh\r")
    c.expect([r"\$", "#", pexpect.TIMEOUT], timeout=15)
    c.sendline("stty rows 400")
    c.sendline(f"{rcmd}; echo __DONE__")
    c.expect("__DONE__", timeout=120)
    c.expect([r"\$", pexpect.TIMEOUT], timeout=5)
    c.sendline("exit\r")
    c.close(force=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("port", type=int)
    ap.add_argument("user")
    ap.add_argument("--key")
    ap.add_argument("--password")
    ap.add_argument("--cmd", default="id")
    a = ap.parse_args()
    run(a.host, a.port, a.user, a.key, a.password, a.cmd)
