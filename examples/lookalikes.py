#!/usr/bin/env python3
"""List registered domains that look like yours, newest first.

    export UIDOMAINS_API_KEY="your-key"
    python3 lookalikes.py yourbrand.com

A lookalike is not proof of abuse: many belong to unrelated, legitimate owners.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

if len(sys.argv) != 2:
    sys.exit("Usage: python3 lookalikes.py yourbrand.com")
key = os.environ.get("UIDOMAINS_API_KEY")
if not key:
    sys.exit("Set UIDOMAINS_API_KEY first. Free keys: https://www.uidomains.com/domain-api")

request = urllib.request.Request(
    "https://www.uidomains.com/api/v1/domains/" + urllib.parse.quote(sys.argv[1], safe="") + "/lookalikes",
    headers={"Authorization": f"Bearer {key}", "User-Agent": "uidomains-examples/1.0"},
)
try:
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)["data"]
except urllib.error.HTTPError as error:
    sys.exit(f"{error.code}: {error.read().decode(errors='replace')[:500]}")

print(f"{data['checked']} variations checked, {len(data['registered'])} listed as registered")
for row in sorted(data["registered"], key=lambda r: r.get("firstSeen") or "", reverse=True):
    print(f"{row.get('firstSeen') or 'unknown':<12}{row['domain']}")
