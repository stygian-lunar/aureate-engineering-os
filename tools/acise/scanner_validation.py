#!/usr/bin/env python3
"""Discover and validate locally installed ACISE scanners."""

import json
import shutil
import subprocess
import sys
from pathlib import Path


INVENTORY = Path(__file__).with_name("scanner_inventory.json")


def resolve_command(commands):
    for command in commands:
        resolved = shutil.which(command)
        if resolved:
            return resolved
    return None


def inspect_scanner(scanner):
    executable = resolve_command(scanner["commands"])
    if not executable:
        return {
            "name": scanner["name"],
            "status": "UNAVAILABLE",
            "reason": "No supported executable found in PATH",
        }

    try:
        completed = subprocess.run(
            [executable] + scanner["version_args"],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        output = (completed.stdout or completed.stderr).strip()
        return {
            "name": scanner["name"],
            "status": "AVAILABLE",
            "executable": executable,
            "exit_code": completed.returncode,
            "version_output": output[:500],
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {
            "name": scanner["name"],
            "status": "VALIDATION_FAILED",
            "executable": executable,
            "reason": str(exc),
        }


def main():
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    if not inventory.get("scanners"):
        print("Scanner inventory is empty.", file=sys.stderr)
        return 1

    results = [inspect_scanner(scanner) for scanner in inventory["scanners"]]
    print(json.dumps(results, indent=2))
    unavailable = sum(item["status"] == "UNAVAILABLE" for item in results)
    failures = sum(item["status"] == "VALIDATION_FAILED" for item in results)
    if unavailable or failures:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
