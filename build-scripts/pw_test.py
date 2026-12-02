import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page()
    r = pg.goto("https://velomora.com/products/strapless-adhesive-bra", wait_until="domcontentloaded", timeout=45000)
    print(r.status, len(pg.content()))
    b.close()
