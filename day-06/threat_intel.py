# Day 6: threat intel. Check every outside address in today's logs against the blocklist other teams shared.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D

auth, web, fw = D.logs(MY_SET); bl = set(D.blocklist(MY_SET))
seen = {}
for name, lines, key in (("auth", auth, "src"), ("web", web, "src"), ("fw", fw, "dst")):
    for l in lines:
        ip = D.parse(l)[key]
        seen.setdefault(ip, set()).add(name)
hits = sorted(ip for ip in seen if ip in bl)
print("Blocklist size:", len(bl), "| addresses seen today:", len(seen))
for ip in hits:
    print(f"  MATCH {ip} seen in: {', '.join(sorted(seen[ip]))}")
print("No match does NOT mean safe: a new attacker is on no list yet.")
print(f"Summary: {len(hits)} blocklist match(es)" + (f": {hits[0]} in {', '.join(sorted(seen[hits[0]]))}" if hits else ""))
