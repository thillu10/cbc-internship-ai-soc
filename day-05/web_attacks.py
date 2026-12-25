# Day 5: web attacks in the web log. Look for SQL injection, cross-site scripting (XSS) and path traversal patterns.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
import re
from collections import Counter

_, web, _ = D.logs(MY_SET)
RULES = {"SQL injection": re.compile(r"union\s+select|'\s*or\s*'1'='1|\bor\s+1=1", re.I),
         "XSS": re.compile(r"<script", re.I), "Path traversal": re.compile(r"\.\./")}
hits, by_ip = Counter(), Counter()
for l in web:
    d = D.parse(l)
    for name, rx in RULES.items():
        if rx.search(d["path"]):
            hits[name] += 1; by_ip[d["src"]] += 1
            if hits[name] == 1:
                print(f"{name:<15} {d['time']} {d['src']} {d['path'][:60]} -> {d['status']}")
print("Hits per type:", dict(hits) or "none")
top = by_ip.most_common(1)
print(f"Summary: {sum(hits.values())} attack requests ({len(hits)} types)" + (f", most from {top[0][0]}" if top else ""))
