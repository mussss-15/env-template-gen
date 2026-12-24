#!/usr/bin/env python3
"""Strip secret values from .env files to produce safe .env.example files."""

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a sanitized .env.example by stripping values from a .env file."
    )
    parser.add_argument("file", nargs="?", default=".env", help="Input .env file (default: .env).")
    parser.add_argument("--placeholder", default="", help="Replacement placeholder for values (default: empty).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.file == "-":
        lines = sys.stdin.read().splitlines()
    else:
        p = Path(args.file)
        if not p.is_file():
            print(f"Error: file not found: {p}", file=sys.stderr)
            return 1
        lines = p.read_text(encoding="utf-8").splitlines()

    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            print(line)
            continue
        if "=" in line:
            key, _ = line.split("=", 1)
            print(f"{key}={args.placeholder}")
        else:
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
