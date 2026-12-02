"""Opens the Velomora redesign preview on your computer.

    python serve_preview.py            -> http://localhost:4361
    python serve_preview.py 8080       -> http://localhost:8080

Needs only Python 3.8 or newer (nothing to install). It serves the folder `preview-site/` next to this file
and understands "clean" addresses like /products/boob-tapes (no .html), the same way Shopify and Vercel do.
Only reachable from your own computer (127.0.0.1). Stop it with Ctrl+C.
"""
import functools, http.server, os, sys, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "preview-site")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4361


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = path.split("?", 1)[0].split("#", 1)[0]
        full = os.path.join(ROOT, p.lstrip("/"))
        if os.path.isdir(full):
            if os.path.exists(full.rstrip("/\\") + ".html"):
                return full.rstrip("/\\") + ".html"
            if os.path.exists(os.path.join(full, "index.html")):
                return os.path.join(full, "index.html")
        elif not os.path.exists(full) and os.path.exists(full + ".html"):
            return full + ".html"
        return full

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")   # always show the latest files while editing
        super().end_headers()

    def log_message(self, *args):
        pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128     # a page opens many images at once; the default backlog of 5 made Windows refuse connections
    daemon_threads = True


if __name__ == "__main__":
    if not os.path.isdir(ROOT):
        sys.exit("preview-site/ folder not found next to serve_preview.py. Unzip the whole package first.")
    srv = Server(("127.0.0.1", PORT), functools.partial(Handler, directory=ROOT))
    url = f"http://localhost:{PORT}"
    print(f"Velomora preview running at {url}  (Ctrl+C to stop)")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("stopped")
