#!/usr/bin/env python3
"""Local preview server that approximates Cloudflare Pages pretty URLs."""
from __future__ import annotations
import posixpath, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "htdocs"

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = urllib.parse.unquote(parsed.path)
        # pretty URL: /FAQ -> FAQ.html, /about/ -> about/index.html
        candidate = self._resolve(path)
        if candidate is None and not path.endswith("/"):
            # try as directory
            if (ROOT / path.lstrip("/")).is_dir():
                self.send_response(308)
                loc = path + "/" + (("?" + parsed.query) if parsed.query else "")
                self.send_header("Location", loc)
                self.end_headers()
                return
        if candidate is None and path + ".html" and (ROOT / (path.lstrip("/") + ".html")).is_file():
            # emulate CF 308 to extensionless? serve the file at this path instead (easier for tests)
            self.path = path + ".html"
            return super().do_GET()
        if candidate is not None:
            rel = "/" + str(candidate.relative_to(ROOT))
            if rel.endswith("/index.html") and path.endswith("/"):
                self.path = rel
            elif rel.endswith(".html") and not path.endswith(".html"):
                self.path = rel
            else:
                self.path = rel
            if parsed.query:
                self.path += "?" + parsed.query
            return super().do_GET()
        # 404
        self.send_response(404)
        body = (ROOT / "404.html").read_bytes()
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _resolve(self, path: str) -> Path | None:
        path = posixpath.normpath(path)
        if path == "/":
            p = ROOT / "index.html"
            return p if p.is_file() else None
        rel = path.lstrip("/")
        p = ROOT / rel
        if p.is_file():
            return p
        if path.endswith("/"):
            idx = p / "index.html"
            return idx if idx.is_file() else None
        if p.is_dir() and (p / "index.html").is_file():
            return p / "index.html"
        html = ROOT / (rel + ".html")
        if html.is_file():
            return html
        return None

    def log_message(self, fmt, *args):
        pass

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
