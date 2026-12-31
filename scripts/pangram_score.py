#!/usr/bin/env python3
"""Score a text file with Pangram. Usage: pangram_score.py FILE [--max-usd N]
Needs env PANGRAM_API_KEY. Prints headline, fractions, cost, and every window with its label.
Writes the full JSON next to the file as FILE.pangram.json. Never prints the key."""
import os, sys, json, time, math, urllib.request, urllib.error
BASE = "https://text.external-api.pangram.com"
KEY = os.environ.get("PANGRAM_API_KEY") or sys.exit("PANGRAM_API_KEY not set")
def req(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE + path, data=data, method=method, headers={"x-api-key": KEY, "Content-Type": "application/json"})
    for i in range(4):
        try:
            with urllib.request.urlopen(r, timeout=60) as resp: return json.loads(resp.read().decode())
        except urllib.error.HTTPError as e: sys.exit(f"HTTP {e.code}: {e.read().decode()[:300]}")
        except Exception:
            if i == 3 or method == "POST": raise
            time.sleep(3)
path = sys.argv[1]
cap = float(sys.argv[sys.argv.index("--max-usd")+1]) if "--max-usd" in sys.argv else None
text = open(path).read().strip()
words = len([w for w in text.split() if any(c.isalnum() for c in w)])
cost = math.ceil(words/100)*0.05
print(f"Estimated cost: ${cost:.2f} for {words} words")
if cap is not None and cost > cap: sys.exit(f"Stop: over your --max-usd cap of ${cap:.2f}. Nothing was sent.")
b0 = req("GET", "/balance")["available_balance_usd"]
tid = req("POST", "/task", {"text": text, "model": "pangram-4.2", "public_dashboard_link": False})["task_id"]
for _ in range(90):
    time.sleep(2); res = req("GET", "/task/" + tid)
    if res.get("stage") in ("STAGE_SUCCESS", "STAGE_FAILED"): break
time.sleep(2); b1 = req("GET", "/balance")["available_balance_usd"]
json.dump({"result": res, "balance_before": b0, "balance_after": b1}, open(path + ".pangram.json", "w"), indent=2)
print(f"{res.get('headline')} | version {res.get('version')} | words {words}")
print(f"fraction_ai {res.get('fraction_ai')} | ai_assisted {res.get('fraction_ai_assisted')} | human {res.get('fraction_human')}")
print(f"balance {b0} -> {b1}")
for i, w in enumerate(res.get("windows") or []):
    t = " ".join((w.get("text") or "").split())
    print(f"[{i}] {w.get('label')} ({w.get('confidence')}) chars {w.get('start_index')}-{w.get('end_index')}: {t[:160]}")
