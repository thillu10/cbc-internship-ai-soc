# Day 3: brute force. Many failed sign-ins from ONE address in a short time. Count fails per address per 10 minutes.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
from collections import defaultdict

auth, _, _ = D.logs(MY_SET)
win = defaultdict(int)
for l in auth:
    d = D.parse(l)
    if d["result"] == "FAIL":
        win[(d["src"], d["minute"] // 10)] += 1
hits = {(ip, w): n for (ip, w), n in win.items() if n >= 5}
for (ip, w), n in sorted(hits.items()):
    print(f"BRUTE FORCE? {ip} made {n} failed sign-ins between {w * 10 // 60:02d}:{w * 10 % 60:02d} and +10 min")
ips = sorted({ip for ip, _ in hits})
print("Normal fails (people mistyping) stay under the line:", sum(1 for k, n in win.items() if n < 5))
print(f"Summary: {len(ips)} address(es) with brute force: {', '.join(ips) or 'none'}")
