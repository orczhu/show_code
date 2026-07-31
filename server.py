#!/usr/bin/env python3
import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs

CODE_DIR = Path(__file__).parent / "code"


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/tree":
            self._json(build_tree())
        elif parsed.path == "/api/file":
            params = parse_qs(parsed.query)
            rel = params.get("path", [None])[0]
            self._serve_file(rel)
        else:
            super().do_GET()

    def _json(self, data):
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def _serve_file(self, rel):
        if not rel:
            self.send_error(400, "Missing path")
            return
        target = (CODE_DIR / rel).resolve()
        # Safety: must stay inside CODE_DIR
        if not str(target).startswith(str(CODE_DIR.resolve())):
            self.send_error(403, "Forbidden")
            return
        if not target.is_file():
            self.send_error(404, "Not found")
            return
        body = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass  # suppress request logs


def build_tree():
    tree = {}
    if not CODE_DIR.exists():
        return tree
    for company_dir in sorted(CODE_DIR.iterdir()):
        if not company_dir.is_dir() or company_dir.name.startswith("."):
            continue
        files = sorted(
            f for f in company_dir.iterdir()
            if f.is_file() and not f.name.startswith(".")
        )
        if files:
            tree[company_dir.name] = [f.name for f in files]
    return tree


if __name__ == "__main__":
    port = 8000
    print(f"Serving at http://localhost:{port}")
    HTTPServer(("", port), Handler).serve_forever()
