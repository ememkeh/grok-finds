"""Save finds.txt into this repo. Usage: GROK_FINDS_TOKEN=... python3 save.py finds.txt
Prints only OK or the error number. Never prints the key."""
import base64, json, os, sys, urllib.request, urllib.error
URL = "https://api.github.com/repos/ememkeh/grok-finds/contents/finds.txt"
KEY = os.environ["GROK_FINDS_TOKEN"].strip()
H = {"Authorization": "Bearer " + KEY, "Accept": "application/vnd.github+json", "User-Agent": "x-search"}

def call(method, body=None):
    r = urllib.request.Request(URL, method=method, headers=H, data=json.dumps(body).encode() if body else None)
    with urllib.request.urlopen(r, timeout=30) as x:
        return json.load(x)

text = open(sys.argv[1], encoding="utf-8").read()
if not text.startswith("run:"):
    sys.exit("first line must start with run:")
try:
    sha = call("GET")["sha"]
except urllib.error.HTTPError as e:
    if e.code != 404:
        sys.exit(f"FAILED {e.code}")
    sha = None
try:
    call("PUT", {"message": "finds", "content": base64.b64encode(text.encode()).decode(), **({"sha": sha} if sha else {})})
    print("OK")
except urllib.error.HTTPError as e:
    sys.exit(f"FAILED {e.code}")
