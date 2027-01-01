# project/detect.py: the detections of the triage bot and the incident kind. Used by Day 12 to 15.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
import re
from collections import defaultdict

WEB = re.compile(r"union\s+select|'\s*or\s*'1'='1|\bor\s+1=1|<script|\.\./", re.I)


def findings(auth, web, fw):
    out = []
    win, fails = defaultdict(int), defaultdict(int)
    for l in auth:
        d = D.parse(l)
        if d["result"] == "FAIL":
            win[(d["src"], d["minute"] // 10)] += 1; fails[(d["src"], d["user"])] += 1
        else:
            if fails[(d["src"], d["user"])] >= 5:
                out.append({"kind": "account_taken", "time": d["time"], "who": d["user"], "ip": d["src"], "host": d["host"]})
            if d["minute"] < 6 * 60:
                out.append({"kind": "odd_hour", "time": d["time"], "who": d["user"], "ip": d["src"], "host": d["host"]})
    for (ip, w), n in win.items():
        if n >= 5:
            out.append({"kind": "brute_force", "time": f"{w * 10 // 60:02d}:{w * 10 % 60:02d}:00", "who": "", "ip": ip, "host": "web-01"})
    for l in web:
        d = D.parse(l)
        if WEB.search(d["path"]):
            out.append({"kind": "web_attack", "time": d["time"], "who": "", "ip": d["src"], "host": "web-01"})
    tot, first = defaultdict(int), {}
    for l in fw:
        d = D.parse(l); k = (d["host"], d["dst"]); tot[k] += int(d["bytes"]); first.setdefault(k, d["time"])
    for (h, ip), v in tot.items():
        if v > 1_000_000:
            out.append({"kind": "exfil", "time": first[(h, ip)], "who": "", "ip": ip, "host": h, "mb": round(v / 1e6, 1)})
    return sorted(out, key=lambda f: f["time"])


def incident_kind(fs):
    k = {f["kind"] for f in fs}
    if "brute_force" in k and "account_taken" in k: return "bruteforce"
    if "web_attack" in k: return "webattack"
    if "odd_hour" in k and "exfil" in k: return "insider"
    return "none"
