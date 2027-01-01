# Day 12 (project): test the triage bot on days where WE know the answer, plus a calm day.
MY_SET = 2   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds soc_data.py in your repo
import soc_data as D
sys.path.insert(0, "project")
import detect

tests = []
for kind in D.KINDS:
    fs = detect.findings(*D.logs(MY_SET, kind=kind, start=600))
    tests.append((f"{kind}: right incident kind", detect.incident_kind(fs) == kind))
    tests.append((f"{kind}: exfil found", any(f["kind"] == "exfil" for f in fs)))
calm = detect.findings(*D.logs(MY_SET, kind="none"))
tests.append(("calm day: kind none", detect.incident_kind(calm) == "none"))
tests.append(("calm day: no exfil", not any(f["kind"] == "exfil" for f in calm)))
tests.append(("your day: right kind", detect.incident_kind(detect.findings(*D.logs(MY_SET))) == D.org(MY_SET)["kind"]))
for name, ok in tests:
    print(("PASS " if ok else "FAIL ") + name)
passed = sum(ok for _, ok in tests)
assert passed == len(tests), "fix project/detect.py until every test passes"
print(f"Summary: {passed}/{len(tests)} tests passed")
