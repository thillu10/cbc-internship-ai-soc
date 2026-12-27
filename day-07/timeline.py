# Day 7: one timeline. Put every line about the suspect (address, user or host) from all 3 logs in time order.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D

auth, web, fw = D.logs(MY_SET)
big = [D.parse(l) for l in fw if int(D.parse(l)["bytes"]) > 300000]
suspect = big[0]["dst"] if big else ""                   # start from the biggest clue: a large upload
host = big[0]["host"] if big else ""
users = {D.parse(l)["user"] for l in auth if D.parse(l)["host"] == host and D.parse(l)["result"] == "OK" and (D.parse(l)["src"] == suspect or D.parse(l)["minute"] < 6 * 60)}
ev = []
for src, lines in (("auth", auth), ("web", web), ("fw", fw)):
    for l in lines:
        d = D.parse(l)
        if suspect in (d.get("src"), d.get("dst")) or (src == "auth" and d.get("user") in users and d["result"] == "OK" and d["host"] == host and (d["minute"] < 6 * 60 or d["src"] == suspect)) or (src == "fw" and d["host"] == host and int(d["bytes"]) > 300000):
            ev.append((d["time"], src, l.split(" ", 2)[2][:80]))
ev.sort()
for e in ev[:12]:
    print(f"{e[0]} [{e[1]}] {e[2]}")
if len(ev) > 12:
    print(f"... {len(ev) - 12} more")
print(f"Summary: {len(ev)} events in the timeline from {ev[0][0]} to {ev[-1][0]}" if ev else "Summary: no events")
