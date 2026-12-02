"""Fetch the live velomora.com server HTML (read-only, gentle pace) into _build/raw/.
Uses real Chrome through Playwright (plain urllib gets rate limited with HTTP 429).
Run: python -I -X utf8 fetch.py
"""
import json, os, re, sys, time, html
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw")
os.makedirs(RAW, exist_ok=True)
BASE = "https://velomora.com"


def slug(path):
    p = path.strip("/") or "home"
    p = re.sub(r"[^A-Za-z0-9._-]+", "__", p)
    return p + ".html"


def url_list():
    sm = json.load(open(os.path.join(HERE, "sitemap_urls.json"), encoding="utf8"))
    urls = ["/"]
    for _, lst in sm.items():
        for u in lst:
            if u.startswith(BASE) and not u.endswith(".md") and "sitemap" not in u:
                urls.append(u[len(BASE):] or "/")
    urls += ["/collections/all", "/cart", "/blogs/journal"]
    for n in range(2, 12):
        urls.append(f"/blogs/journal?page={n}")
    for p in ("privacy-policy", "refund-policy", "terms-of-service", "shipping-policy", "contact-information"):
        urls.append(f"/policies/{p}")
    urls.append("/products.json?limit=250")
    urls.sort(key=lambda u: 1 if u.startswith("/blogs/journal/") else 0)
    seen, out = set(), []
    for u in urls:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def main():
    out = url_list()
    print(len(out), "urls", flush=True)
    log = {}
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        ctx = b.new_context(java_script_enabled=False, locale="en-IN",
                            viewport={"width": 1440, "height": 900})
        ctx.route("**/*", lambda route: route.abort()
                  if route.request.resource_type in ("image", "media", "font", "stylesheet", "script", "other")
                  else route.continue_())
        pg = ctx.new_page()
        for i, u in enumerate(out):
            fn = os.path.join(RAW, slug(u.replace("?", "_")))
            if u.startswith("/products.json"):
                fn = os.path.join(HERE, "products.json")
            if os.path.exists(fn) and os.path.getsize(fn) > 2000:
                continue
            code, body = 0, ""
            for attempt in range(8):
                try:
                    r = pg.goto(BASE + u, wait_until="domcontentloaded", timeout=45000)
                    code = r.status
                    body = r.text() if code == 200 else ""
                except Exception as e:
                    code = -1
                if code == 200 or code == 404:
                    break
                print("   retry", code, u, flush=True)
                time.sleep(30 * (attempt + 1))
            log[u] = code
            if body:
                open(fn, "w", encoding="utf8").write(body)
            print(i, code, u, len(body), flush=True)
            time.sleep(1.6)
        b.close()
    json.dump(log, open(os.path.join(HERE, "fetch_log.json"), "w"), indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    main()
