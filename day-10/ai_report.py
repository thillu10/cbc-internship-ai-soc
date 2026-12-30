# Day 10: AI drafts the incident summary, your code checks it: every IP address and time in it must be in the evidence.
# With no API key an offline stub writes the draft.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
import json, re, urllib.request

auth, web, fw = D.logs(MY_SET)
big = [D.parse(l) for l in fw if int(D.parse(l)["bytes"]) > 300000]
ev = {"company": D.org(MY_SET)["biz"], "outside_address": big[0]["dst"], "host": big[0]["host"],
      "first_upload": big[0]["time"][:5], "uploads": len(big), "megabytes": round(sum(int(b["bytes"]) for b in big) / 1e6, 1)}


def stub(e, lie=False):
    t = (f"At {e['first_upload']} host {e['host']} of {e['company']} started sending data to {e['outside_address']}: "
         f"{e['uploads']} large uploads, {e['megabytes']} MB in total. Treat it as a possible data theft.")
    return t + (" The attack came from 10.9.9.9." if lie else "")


def real(e):
    body = {"model": os.environ.get("LLM_MODEL", ""), "messages": [{"role": "system", "content": "Write a 2-sentence SOC incident summary using ONLY these facts."}, {"role": "user", "content": json.dumps(e)}]}
    req = urllib.request.Request(os.environ["LLM_API_URL"], json.dumps(body).encode(), {"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["LLM_API_KEY"]})
    return json.load(urllib.request.urlopen(req, timeout=30))["choices"][0]["message"]["content"]


def check(text):
    ok = {ev["outside_address"], ev["first_upload"]}
    found = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b|\b\d{2}:\d{2}\b", text)
    return [x for x in found if x not in ok]


draft = real(ev) if os.environ.get("LLM_API_KEY") else stub(ev)
bad = check(draft); trap = check(stub(ev, lie=True))
print("Draft:", draft)
print("Not in the evidence:", bad or "none")
print("Trap test (a made-up address):", "caught " + ", ".join(trap) if trap else "MISSED")
assert trap
print(f"Summary: draft checked, {len(bad)} wrong item(s), trap caught")
