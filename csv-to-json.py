#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""csv-to-json: convert a CSV file into JSON.

Problem: you have data in a CSV file, but the tool or API you need to
feed it to only accepts JSON.
"""

import argparse
import csv
import json
import sys


def main():
    parser = argparse.ArgumentParser(
        description="Convert a CSV file to JSON.")
    parser.add_argument("csv_file", help="input CSV file")
    parser.add_argument("-o", "--output",
                        help="output JSON file (default: print to stdout)")
    parser.add_argument("--indent", type=int, default=2,
                        help="JSON indent spaces (default: 2)")
    args = parser.parse_args()

    try:
        with open(args.csv_file, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"Error: file not found: {args.csv_file}", file=sys.stderr)
        return 1
    except csv.Error as exc:
        print(f"Error: could not parse CSV: {exc}", file=sys.stderr)
        return 1

    text = json.dumps(rows, indent=args.indent, ensure_ascii=False)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Wrote {len(rows)} rows to {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
