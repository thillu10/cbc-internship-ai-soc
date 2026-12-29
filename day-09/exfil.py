# Day 9: data leaving the company. Add up the bytes each host sent to each outside address; flag the big ones.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
from collections import defaultdict

_, _, fw = D.logs(MY_SET)
tot = defaultdict(int)
for l in fw:
    d = D.parse(l); tot[(d["host"], d["dst"])] += int(d["bytes"])
normal = sorted(tot.values())[len(tot) // 2]
flag = sorted(((v, h, ip) for (h, ip), v in tot.items() if v > 1_000_000), reverse=True)
print(f"Typical host-to-address total: {normal:,} bytes")
for v, h, ip in flag:
    print(f"  EXFIL? {h} sent {v / 1e6:.1f} MB to {ip}")
print(f"Summary: {len(flag)} flagged flow(s)" + (f"; biggest {flag[0][1]} -> {flag[0][2]} {flag[0][0] / 1e6:.1f} MB" if flag else ""))
