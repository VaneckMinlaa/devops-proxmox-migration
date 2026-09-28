#!/usr/bin/env python3
"""Install ansible-core on a Proxmox node over SSH (lab helper)."""
from __future__ import annotations

import argparse
import sys

import paramiko


def run(client: paramiko.SSHClient, cmd: str) -> int:
    print(f"$ {cmd}")
    stdin, stdout, stderr = client.exec_command(cmd, get_pty=True)
    out = stdout.read().decode("utf-8", errors="replace")
    err = stderr.read().decode("utf-8", errors="replace")
    if out:
        print(out)
    if err:
        print(err, file=sys.stderr)
    return stdout.channel.recv_exit_status()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="192.168.112.128")
    parser.add_argument("--user", default="root")
    parser.add_argument("--password", required=True)
    args = parser.parse_args()

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    print(f"Connecting to {args.user}@{args.host} ...")
    try:
        client.connect(
            args.host,
            username=args.user,
            password=args.password,
            timeout=20,
            allow_agent=False,
            look_for_keys=False,
        )
    except Exception as exc:
        print(f"ERROR: cannot connect: {exc}")
        print("Start pve1/pve2 in VMware first, then retry.")
        return 1

    commands = [
        "export DEBIAN_FRONTEND=noninteractive",
        "apt-get update -y",
        "apt-get install -y ansible-core python3-paramiko sshpass",
        "ansible --version",
        "mkdir -p /root/datacenter-migration",
    ]
    for cmd in commands:
        code = run(client, cmd)
        if code != 0 and "ansible --version" not in cmd:
            print(f"Command failed with {code}: {cmd}")
            client.close()
            return code

    client.close()
    print("OK: ansible-core installed on Proxmox node.")
    print("Next: copy project files to /root/datacenter-migration and run playbooks there.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
