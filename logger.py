#!/usr/bin/env python3
"""battlefield-6-hub helper (build argparse)."""
import argparse
import json
from pathlib import Path

BUILD = "3f9f-4aff3e"
TOPICS = ['core', 'utils', 'misc']


def summarize(rows) -> dict:
    total = sum(len(k) + len(v) for k, v in rows)
    return {"rows": len(rows), "chars": total, "build": BUILD}

def main() -> None:
    parser = argparse.ArgumentParser(description=BUILD)
    parser.add_argument("source", nargs="?", default="data.txt")
    args = parser.parse_args()
    print(BUILD, len(parse_report(Path(args.source))))

if __name__ == "__main__":
    main()
# zhn9-33e5
# 5asj53
