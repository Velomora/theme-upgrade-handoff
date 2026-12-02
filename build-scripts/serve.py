"""Tiny static server with Vercel-style cleanUrls: /products/x -> products/x.html

Also the backend of the layout editor (assets/js/sk-layout.js), localhost only:
  GET  /layout.json   -> the saved section order per page  ({"/": ["template--...__hero", ...]})
  POST /__layout      -> {"page": "/", "order": [..ids..] | null}  saves (or clears) one page's order
The order lives in _build/section_order.json; build.py bakes it into the HTML on the next build.
"""
import http.server, json, os, re, subprocess, sys, functools, tempfile, threading

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(os.path.dirname(HERE), "site")
ORDER_FILE = os.path.join(HERE, "section_order.json")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4361
ID_OK = re.compile(r"^[A-Za-z0-9_.:\-]{1,120}$")


def read_orders():
    try:
        with open(ORDER_FILE, encoding="utf8") as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def write_orders(d):
    fd, tmp = tempfile.mkstemp(dir=HERE, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ORDER_FILE)


_building = {}
_lock = threading.Lock()


def rebuild(page):
    """Bake the saved order into that one page (about a second). Saves that arrive meanwhile trigger one more pass."""
    with _lock:
        if page in _building:
            _building[page] = True
            return
        _building[page] = False

    def run():
        while True:
            try:
                subprocess.run([sys.executable, "-X", "utf8", os.path.join(HERE, "build.py"), "=" + page], cwd=HERE,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
            except (OSError, subprocess.SubprocessError):
                pass
            with _lock:
                if _building.get(page):
                    _building[page] = False
                    continue
                _building.pop(page, None)
                return
    threading.Thread(target=run, daemon=True).start()


class H(http.server.SimpleHTTPRequestHandler):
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
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _json(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/layout.json":
            return self._json(200, read_orders())
        return super().do_GET()

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/__layout":
            return self._json(404, {"ok": False})
        origin = self.headers.get("Origin")
        if origin and origin not in (f"http://localhost:{PORT}", f"http://127.0.0.1:{PORT}"):
            return self._json(403, {"ok": False})  # only this preview's own pages may save a layout
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > 20000:
                raise ValueError("size")
            d = json.loads(self.rfile.read(n).decode("utf8"))
            page, order = d.get("page"), d.get("order")
            if not isinstance(page, str) or not page.startswith("/") or len(page) > 200:
                raise ValueError("page")
            orders = read_orders()
            if order is None:
                orders.pop(page, None)
            else:
                if not isinstance(order, list) or len(order) > 80 or not all(isinstance(x, str) and ID_OK.match(x) for x in order):
                    raise ValueError("order")
                orders[page] = order
            write_orders(orders)
            rebuild(page)
            return self._json(200, {"ok": True})
        except (ValueError, KeyError, UnicodeDecodeError, OSError):
            return self._json(400, {"ok": False})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    class Srv(http.server.ThreadingHTTPServer):
        request_queue_size = 128        # the default backlog of 5 made Windows refuse connections when a page opens many images at once
        daemon_threads = True
    Srv(("127.0.0.1", PORT), functools.partial(H, directory=ROOT)).serve_forever()
