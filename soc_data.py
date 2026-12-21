"""Practice data of the AI SOC Analyst internship (CareerByteCode). Plain Python 3, nothing to install. DEFENCE ONLY:
you read logs that already happened and decide what to do; nothing here attacks anything.
Every set (1-20) is the small network of another business, with one day of logs (1 Dec 2026): sign-ins (auth.log),
web requests (web.log), firewall traffic (fw.log), the SIEM alert queue and a threat-intel blocklist, and ONE attack
hidden in it. All IPs are from the documentation ranges (192.0.2.x, 198.51.100.x, 203.0.113.x)."""
import json, os, random

SHOPS = ["Anna Bakery", "Kumar Mobiles", "Green Leaf Cafe", "Sri Textiles", "Book Nook", "Fresh Mart", "Spark Electricals",
         "Glow Salon", "Fit Zone", "Paws Pet Store", "Toy Planet", "Sweet Spot", "Print Hub", "Cycle World", "Herbal Care",
         "Pizza Corner", "Shoe Box", "Craft Studio", "Tech Fix", "Flower Bay"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]
KINDS = ["bruteforce", "webattack", "insider"]       # logs(s, kind="none") gives a calm day
USERS = ["anita", "bala", "chitra", "dev", "ezhil", "farah"]
HOSTS = {"web-01": 3, "pos-01": 4, "db-01": 5, "office-pc": 2}   # host -> how valuable it is (1 to 5)
DAY = "2026-12-01"


def org(s):
    s = max(1, min(20, int(s))); r = random.Random(4000 + s)
    return {"set": s, "biz": SHOPS[s - 1], "city": CITIES[s - 1], "kind": KINDS[(s - 1) % 3], "start": r.randint(9 * 60, 18 * 60),
            "attacker": f"203.0.113.{r.randint(10, 250)}", "victim": USERS[r.randint(0, 5)]}


def shop(s):
    o = org(s); return {"set": o["set"], "biz": o["biz"], "city": o["city"], "kind": "small business network"}


def t(m, sec):
    return f"{DAY} {m // 60:02d}:{m % 60:02d}:{sec:02d}"


def logs(s, kind=None, start=None, seed=0):
    """(auth, web, fw) lists of lines, sorted by time."""
    o = org(s); kind = kind or o["kind"]; start = o["start"] if start is None else start
    r = random.Random(8000 + 17 * o["set"] + seed); atk = o["attacker"] if seed == 0 else f"203.0.113.{r.randint(10, 250)}"
    vic = o["victim"]; home = {u: f"192.0.2.{20 + i}" for i, u in enumerate(USERS)}
    auth, web, fw = [], [], []
    for m in range(24 * 60):
        if 8 * 60 <= m <= 20 * 60 and r.random() < 0.06:
            u = USERS[r.randint(0, 5)]; ok = r.random() > 0.08
            auth.append(f"{t(m, r.randint(0, 59))} sshd host={list(HOSTS)[r.randint(0, 3)]} user={u} src={home[u]} result={'OK' if ok else 'FAIL'}")
        if r.random() < 0.5:
            p = ["/", "/menu", "/cart", "/checkout", "/products?id=" + str(r.randint(1, 40))][r.randint(0, 4)]
            web.append(f"{t(m, r.randint(0, 59))} src=198.51.100.{r.randint(2, 250)} GET {p} 200")
        if r.random() < 0.05:
            fw.append(f"{t(m, r.randint(0, 59))} host={list(HOSTS)[r.randint(0, 3)]} dst=198.51.100.{r.randint(2, 250)} bytes={r.randint(2000, 40000)} dir=out")
    if r.random() < 1:   # a harmless scanner every day (a false positive to learn from)
        for k in range(3):
            web.append(f"{t(3 * 60 + k, 5)} src=198.51.100.99 GET /robots.txt 404")
    if kind == "bruteforce":
        for k in range(40):
            auth.append(f"{t(start + k // 6, (k * 9) % 60)} sshd host=web-01 user={vic} src={atk} result=FAIL")
        auth.append(f"{t(start + 7, 30)} sshd host=web-01 user={vic} src={atk} result=OK")
        for k in range(6):
            fw.append(f"{t(start + 9 + k, 10)} host=db-01 dst={atk} bytes={r.randint(400000, 900000)} dir=out")
    elif kind == "webattack":
        probes = ["/products?id=1' OR '1'='1", "/products?id=1 UNION SELECT user,pass FROM users--", "/search?q=<script>alert(1)</script>",
                  "/../../etc/passwd", "/products?id=2 OR 1=1--", "/admin"]
        for k in range(18):
            p = probes[k % 6]; code = 200 if p == "/admin" and k >= 12 else (500 if "id=" in p else 404)
            web.append(f"{t(start + k // 3, (k * 7) % 60)} src={atk} GET {p} {code}")
        for k in range(5):
            fw.append(f"{t(start + 7 + k, 40)} host=web-01 dst={atk} bytes={r.randint(300000, 700000)} dir=out")
    elif kind == "insider":
        night = 2 * 60 + (start % 60)
        auth.append(f"{t(night, 12)} sshd host=db-01 user={vic} src=192.0.2.200 result=OK")
        for k in range(8):
            fw.append(f"{t(night + 2 + k, 20)} host=db-01 dst=198.51.100.200 bytes={r.randint(500000, 1200000)} dir=out")
    return sorted(auth), sorted(web), sorted(fw)


def blocklist(s, seed=0):
    """Threat-intel: IPs other teams saw attacking. The attacker of bruteforce + webattack days is on it."""
    o = org(s); r = random.Random(9100 + o["set"])
    ips = {f"203.0.113.{r.randint(10, 250)}" for _ in range(12)} | {o["attacker"]}
    return sorted(ips)


def parse(line):
    """'2026-12-01 10:05:22 sshd host=web-01 user=anita src=1.2.3.4 result=FAIL' -> {'time', 'minute', 'host', ...}"""
    parts = line.split(" ")
    d = {"time": parts[1], "minute": int(parts[1][:2]) * 60 + int(parts[1][3:5])}
    for p in parts[2:]:
        if p == "GET":
            break                                     # the rest is the web path: never split it
        if "=" in p:
            k, v = p.split("=", 1); d[k] = v
    if " GET " in line:
        rest = line.split(" GET ", 1)[1]; d["path"], d["status"] = rest.rsplit(" ", 1)[0], int(rest.rsplit(" ", 1)[1])
    return d


def alerts(s, kind=None, start=None, seed=0):
    """The SIEM alert queue: simple rules, so it has real alerts AND noise (false positives)."""
    auth, web, fw = logs(s, kind, start, seed); out = []
    for l in auth:
        d = parse(l)
        if d["result"] == "FAIL" and not d["src"].startswith("203."):
            out.append({"time": d["time"], "rule": "Failed sign-in", "severity": "low", "host": d["host"], "src": d["src"]})
        if d["result"] == "OK" and d["minute"] < 6 * 60:
            out.append({"time": d["time"], "rule": "Night sign-in", "severity": "medium", "host": d["host"], "src": d["src"]})
    fails = {}
    for l in auth:
        d = parse(l)
        if d["result"] == "FAIL":
            fails.setdefault(d["src"], []).append(d["minute"])
    for ip, ms in fails.items():
        if len(ms) >= 5:
            out.append({"time": f"{ms[4] // 60:02d}:{ms[4] % 60:02d}:00", "rule": "Many failed sign-ins", "severity": "high", "host": "web-01", "src": ip})
    for l in web:
        d = parse(l)
        if d["status"] == 404 and "robots" in d["path"]:
            out.append({"time": d["time"], "rule": "Scanner seen", "severity": "low", "host": "web-01", "src": d["src"]})
        if "UNION" in d["path"] or "OR 1=1" in d["path"]:
            out.append({"time": d["time"], "rule": "SQL injection attempt", "severity": "high", "host": "web-01", "src": d["src"]})
    for l in fw:
        d = parse(l)
        if int(d["bytes"]) > 300000:
            out.append({"time": d["time"], "rule": "Large upload", "severity": "medium", "host": d["host"], "src": d["dst"]})
    return sorted(out, key=lambda a: a["time"])


def write(s, folder="data"):
    auth, web, fw = logs(s); os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "alerts.json"), "w", encoding="utf-8") as f:
        json.dump(alerts(s), f, indent=1)
    for name, lines in (("auth.log", auth), ("web.log", web), ("fw.log", fw), ("blocklist.txt", blocklist(s))):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    return folder
