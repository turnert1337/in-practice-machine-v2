#!/usr/bin/env python3
"""Tiny local capture server: serves the record page, accepts take uploads."""
import os, re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
UP = os.path.join(ROOT, "uploads")
os.makedirs(UP, exist_ok=True)

ALLOWED_ORIGIN = "https://riverside.com"

class H(SimpleHTTPRequestHandler):
    def _cors(self):
        o = self.headers.get("Origin", "")
        if o == ALLOWED_ORIGIN:
            self.send_header("Access-Control-Allow-Origin", o)
            self.send_header("Access-Control-Allow-Private-Network", "true")
            self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "content-type")
    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()
    def do_POST(self):
        if not self.path.startswith("/upload"):
            self.send_error(404); return
        m = re.search(r"name=([A-Za-z0-9_.-]+)", self.path)
        name = m.group(1) if m else "blob.webm"
        name = os.path.basename(name)
        n = int(self.headers.get("Content-Length", 0))
        if n > 200 * 1024 * 1024:
            self.send_error(413); return
        data = self.rfile.read(n)
        with open(os.path.join(UP, name), "wb") as f:
            f.write(data)
        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"ok")
        print(f"saved {name} ({n} bytes)", flush=True)
    def log_message(self, fmt, *a):
        pass

if __name__ == "__main__":
    os.chdir(ROOT)
    print(f"serving on http://localhost:8765  uploads -> {UP}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8765), H).serve_forever()
