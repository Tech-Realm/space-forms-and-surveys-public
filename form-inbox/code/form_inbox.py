#!/usr/bin/env python3
"""Form inbox: a stdlib HTTP endpoint that takes a form POST (urlencoded or JSON), validates it against a form schema,
drops spam (honeypot + min fill time), appends to a CSV (or forwards to a Google Sheets Apps Script web app), and redirects.
usage: form_inbox.py serve <schema.json> <out.csv> [--port 8091]   (binds 127.0.0.1; put a tunnel in front for the web)
       form_inbox.py selftest <schema.json>                        (MIT)"""
import csv
import json
import os
import re
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


def validate(schema, data):
    if data.get(schema.get("honeypot", "website")):
        return "spam"
    started = data.get("_started")
    if started and time.time() - float(started) < schema.get("min_fill_secs", 3):
        return "spam"
    for f in schema["fields"]:
        v = (data.get(f["name"]) or "").strip()
        if f.get("required") and not v:
            return "missing %s" % f["name"]
        if v and f.get("type") == "email" and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", v):
            return "bad email"
        if v and f.get("max_len") and len(v) > f["max_len"]:
            return "%s too long" % f["name"]
        if v and f.get("options") and v not in f["options"]:
            return "bad %s" % f["name"]
    return None


def make_handler(schema, out):
    names = [f["name"] for f in schema["fields"]]

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(min(n, 65536)).decode("utf-8", "replace")
            if "json" in (self.headers.get("Content-Type") or ""):
                data = json.loads(raw or "{}")
            else:
                data = {k: v[0] for k, v in urllib.parse.parse_qs(raw).items()}
            err = validate(schema, data)
            if err == "spam":
                self.send_response(303)  # look successful to bots, store nothing
                self.send_header("Location", schema.get("thanks", "/thanks"))
                self.end_headers()
                return
            if err:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(err.encode())
                return
            row = {k: (data.get(k) or "").strip() for k in names}
            row["received_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            hook = os.environ.get("SHEETS_WEBAPP_URL")
            if hook:
                urllib.request.urlopen(urllib.request.Request(hook, data=json.dumps(row).encode(), headers={"Content-Type": "application/json"}), timeout=20)
            new = not os.path.exists(out)
            with open(out, "a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=names + ["received_at"])
                if new:
                    w.writeheader()
                w.writerow(row)
            self.send_response(303)
            self.send_header("Location", schema.get("thanks", "/thanks"))
            self.end_headers()
    return H


def selftest(schema_p):
    schema = json.load(open(schema_p))
    out = "outcome/out/form-inbox.csv"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        os.remove(out)
    os.environ.pop("SHEETS_WEBAPP_URL", None)
    srv = HTTPServer(("127.0.0.1", 0), make_handler(schema, out))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:%d/submit" % srv.server_port

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    op = urllib.request.build_opener(NoRedirect)

    def post(d, js=False):
        body = json.dumps(d).encode() if js else urllib.parse.urlencode(d).encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json" if js else "application/x-www-form-urlencoded"})
        try:
            return op.open(req, timeout=10).status
        except urllib.error.HTTPError as e:
            return e.code
    old = str(time.time() - 30)
    assert post({"name": "Test Person", "email": "t@example.com", "topic": "sales", "message": "Hi", "_started": old}) == 303
    assert post({"name": "Json Person", "email": "j@example.com", "topic": "support", "message": "Hello", "_started": old}, js=True) == 303
    assert post({"name": "Bot", "email": "b@example.com", "topic": "sales", "message": "x", "website": "http://spam", "_started": old}) == 303
    assert post({"name": "Fast", "email": "f@example.com", "topic": "sales", "message": "x", "_started": str(time.time())}) == 303
    assert post({"name": "No email", "topic": "sales", "message": "x", "_started": old}) == 400
    assert post({"name": "Bad", "email": "not-an-email", "topic": "sales", "message": "x", "_started": old}) == 400
    assert post({"name": "Bad topic", "email": "x@example.com", "topic": "crypto", "message": "x", "_started": old}) == 400
    srv.shutdown()
    rows = list(csv.DictReader(open(out, encoding="utf-8")))
    assert [r["name"] for r in rows] == ["Test Person", "Json Person"], rows
    print("FORM OK 2 stored, 2 spam dropped, 3 invalid rejected")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        selftest(a[1])
    elif a[:1] == ["serve"]:
        port = int(a[a.index("--port") + 1]) if "--port" in a else 8091
        HTTPServer(("127.0.0.1", port), make_handler(json.load(open(a[1])), a[2])).serve_forever()
    else:
        sys.exit(__doc__)
