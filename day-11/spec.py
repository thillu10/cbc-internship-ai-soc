# Day 11 (project): the spec of your SOC triage bot, BEFORE any code. Makes project/SPEC.md.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D

O = D.org(MY_SET)
spec = f"""# SOC triage bot for {O['biz']}: spec

## What it does
Reads one day of sign-ins, web requests and firewall traffic of {O['biz']}, {O['city']},
finds attack behaviour, decides what kind of incident it is, and drafts the response.

## Detections
1. Brute force: 5+ failed sign-ins from one address in 10 minutes.
2. Account taken: a success after those failures.
3. Web attack: SQL injection, XSS or path traversal patterns.
4. Exfiltration: more than 1 MB from one host to one outside address.
5. Odd hour: a real account signs in between 00:00 and 06:00.

## Incident kinds
bruteforce, webattack, insider, or none.

## Rules
- Defence only: read logs, never touch other systems.
- Containment (block, reset, isolate) waits for a human yes.
- Every address and time in a report comes from the logs.

## Measures (Day 14)
- Right kind on at least 8 of 9 replayed days.
- 0 incidents on calm days.
"""
os.makedirs("project", exist_ok=True)
with open("project/SPEC.md", "w", encoding="utf-8") as f:
    f.write(spec)
print(spec)
print("Summary: SPEC.md with 5 detections, 4 kinds, 3 rules and 2 measures")
