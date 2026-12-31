#!/usr/bin/env python3
"""Check domain names with the UI Domains API.

    export UIDOMAINS_API_KEY="your-key"
    python3 check.py example.com nextgreatname.com
    python3 check.py --file names.txt
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

URL = "https://www.uidomains.com/api/v1/domains/availability"
BATCH = 25  # names per request on a free key


def check(domains, key):
    request = urllib.request.Request(
        URL,
        data=json.dumps({"domains": domains}).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "uidomains-examples/1.0",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)["data"]
    except urllib.error.HTTPError as error:
        sys.exit(f"{error.code}: {error.read().decode(errors='replace')[:500]}")


def main():
    parser = argparse.ArgumentParser(description="Check whether domain names are registered.")
    parser.add_argument("domains", nargs="*")
    parser.add_argument("--file", help="text file with one name per line")
    args = parser.parse_args()

    names = list(args.domains)
    if args.file:
        with open(args.file, encoding="utf-8") as handle:
            names += [line.strip() for line in handle if line.strip()]
    if not names:
        parser.error("give at least one domain name")
    key = os.environ.get("UIDOMAINS_API_KEY")
    if not key:
        sys.exit("Set UIDOMAINS_API_KEY first. Free keys: https://www.uidomains.com/domain-api")

    for start in range(0, len(names), BATCH):
        for row in check(names[start:start + BATCH], key):
            if row.get("error"):
                status = f"not checked ({row['error']})"
            else:
                status = "available" if row.get("available") else "registered"
            print(f"{row['domain']}\t{status}")


if __name__ == "__main__":
    main()
