# Day 2: triage. Score each alert (severity x how valuable the host is, plus 2 if the source is on the blocklist)
# and work the top 5 first. Low-value noise goes to the bottom.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D

alerts = D.alerts(MY_SET); bl = set(D.blocklist(MY_SET))
SEV = {"low": 1, "medium": 3, "high": 5}
for a in alerts:
    a["score"] = SEV[a["severity"]] * D.HOSTS.get(a["host"], 1) + (2 if a["src"] in bl else 0)
top = sorted(alerts, key=lambda a: (-a["score"], a["time"]))[:5]
print("Top 5 to look at first:")
for a in top:
    print(f"  score {a['score']:>2}  {a['time']}  {a['rule']:<22} host {a['host']:<9} src {a['src']}")
noise = sum(1 for a in alerts if a["score"] <= 4)
print(f"Summary: top alert '{top[0]['rule']}' (score {top[0]['score']}); {noise} of {len(alerts)} alerts are low-score noise")
