from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True); pg=b.new_page(viewport={"width":1440,"height":900})
    pg.goto("http://localhost:4361/",wait_until="load"); pg.wait_for_timeout(600)
    out=pg.evaluate("""(()=>{const a=document.querySelector('aside');const out=[];const walk=(el,d)=>{if(d>3)return;const c=getComputedStyle(el);out.push(d+' '+el.tagName+'.'+(el.className||'').toString().slice(0,50)+' bg='+c.backgroundColor);[...el.children].slice(0,4).forEach(k=>walk(k,d+1))};walk(a,0);return out})()""")
    for o in out: print(o)
    b.close()
