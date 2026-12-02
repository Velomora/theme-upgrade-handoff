from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width":1440,"height":900})
    pg.goto("http://localhost:4361/products/strapless-adhesive-bra", wait_until="load"); pg.wait_for_timeout(600)
    js = """() => {
      const r = [];
      const sec = document.querySelector('[id$="__attributes"] section') ;
      const walk = (e, d) => { if (d > 5) return; const c = getComputedStyle(e), b = e.getBoundingClientRect();
        r.push('  '.repeat(d) + e.tagName.toLowerCase() + '.' + (e.className.baseVal === undefined ? e.className : '').toString().slice(0, 40) + ' L' + Math.round(b.left) + ' W' + Math.round(b.width) + ' disp=' + c.display + ' jc=' + c.justifyContent + ' pad=' + c.paddingLeft + '/' + c.paddingRight + ' mar=' + c.marginLeft + '/' + c.marginRight + ' gap=' + c.gap + ' ml=' + c.maxWidth);
        for (const k of e.children) walk(k, d + 1); };
      walk(sec, 0);
      return r.slice(0, 26).join('\n');
    }"""
    print(pg.evaluate(js))
    print(pg.evaluate("""() => { const m = document.querySelector('main'); const f = document.querySelector('.shopify-section-group-footer-group'); const c = e => { const s = getComputedStyle(e); return [s.marginTop, s.marginBottom, s.paddingTop, s.paddingBottom].join('/') }; return 'main ' + c(m) + ' footerGroup ' + (f && c(f)) + ' lastSection ' + c(document.querySelector('main>.shopify-section:last-child')) + ' footer sect ' + (f && c(f.firstElementChild)) }"""))
    b.close()
