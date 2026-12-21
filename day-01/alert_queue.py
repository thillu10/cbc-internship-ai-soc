# Day 1: the SOC alert queue. Read the alerts of your company's day and count them by rule and severity.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
import json
from collections import Counter

O = D.org(MY_SET)
D.write(MY_SET)                                  # makes data/alerts.json, auth.log, web.log, fw.log, blocklist.txt
alerts = json.load(open("data/alerts.json", encoding="utf-8"))
print(f"Company: {O['biz']}, {O['city']} (set {O['set']}), day {D.DAY}")
print("Alerts in the queue:", len(alerts))
print("First alert:", alerts[0])
sev = Counter(a["severity"] for a in alerts)
print("By severity:", dict(sev))
for (rule, s), n in Counter((a["rule"], a["severity"]) for a in alerts).most_common():
    print(f"  {n:>3}  {s:<6} {rule}")
print(f"Summary: {len(alerts)} alerts: {sev.get('high', 0)} high, {sev.get('medium', 0)} medium, {sev.get('low', 0)} low")
