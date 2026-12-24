# Day 4: the worst sign: a SUCCESS right after many failures from the same address = the password was probably guessed.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D

auth, _, _ = D.logs(MY_SET)
fails, found = {}, []
for l in auth:
    d = D.parse(l); key = (d["src"], d["user"])
    if d["result"] == "FAIL":
        fails[key] = fails.get(key, 0) + 1
    elif fails.get(key, 0) >= 5:
        found.append((d["time"], d["user"], d["src"], d["host"], fails[key]))
for tm, u, ip, h, n in found:
    print(f"ACCOUNT TAKEN? {tm} user {u} signed in on {h} from {ip} after {n} failures")
print("Next steps (wait for a human yes): reset the password, end the sessions, block the address.")
print(f"Summary: {len(found)} suspicious success(es)" + (f": user {found[0][1]} from {found[0][2]}" if found else ""))
