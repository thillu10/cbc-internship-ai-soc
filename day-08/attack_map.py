# Day 8: map what you found to MITRE ATT&CK (the shared names every SOC uses for attacker behaviour).
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
import re

auth, web, fw = D.logs(MY_SET)
fails = sum(1 for l in auth if "result=FAIL" in l and "src=203." in l)
night = any(D.parse(l)["minute"] < 6 * 60 and "result=OK" in l for l in auth)
sqli = any(re.search(r"union\s+select|or 1=1|'1'='1", l, re.I) for l in web)
admin = any(" /admin 200" in l for l in web)
upload = sum(1 for l in fw if int(D.parse(l)["bytes"]) > 300000)
found = []
if fails >= 5: found.append(("T1110", "Brute Force", f"{fails} failed sign-ins from one outside address"))
if fails >= 5 and any("result=OK" in l and "src=203." in l for l in auth): found.append(("T1078", "Valid Accounts", "a sign-in worked after the failures"))
if sqli: found.append(("T1190", "Exploit Public-Facing Application", "SQL injection in the web log"))
if admin: found.append(("T1190", "Exploit Public-Facing Application", "/admin answered 200 to the attacker"))
if night: found.append(("T1078", "Valid Accounts (odd hour)", "a real account signed in at night"))
if upload: found.append(("T1048", "Exfiltration Over Alternative Protocol", f"{upload} large uploads to one outside address"))
for tid, name, why in found:
    print(f"{tid:<6} {name:<40} because {why}")
ids = sorted({f[0] for f in found})
print(f"Summary: {len(found)} findings mapped to {', '.join(ids) or 'none'}")
