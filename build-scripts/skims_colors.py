from playwright.sync_api import sync_playwright
import colorsys, re, collections, json
JS="""() => {
 const out=[];
 document.querySelectorAll('body *').forEach(e=>{
   const r=e.getBoundingClientRect(); if(r.width<4||r.height<4) return;
   const c=getComputedStyle(e);
   out.push({tag:e.tagName, cls:(typeof e.className==='string'?e.className:'').slice(0,40), col:c.color, bg:c.backgroundColor, w:Math.round(r.width), h:Math.round(r.height), t:(e.children.length? '' : (e.textContent||'').trim().slice(0,30))});
 }); return out;}"""
def parse(s):
    m=re.match(r'rgba?\((\d+), (\d+), (\d+)(?:, ([\d.]+))?\)',s)
    if not m: return None
    r,g,b=map(int,m.groups()[:3]); a=float(m.group(4) or 1)
    return r,g,b,a
def sat(r,g,b):
    h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255); return s,l
res={}
with sync_playwright() as p:
    br=p.chromium.launch(channel="chrome",headless=True)
    for name,url in (('home','https://skims.com/en-in'),('pdp','https://skims.com/en-in/products/skims-ultimate-teardrop-push-up-bra-clay')):
        pg=br.new_page(viewport={"width":1440,"height":900})
        try:
            pg.goto(url,wait_until="domcontentloaded",timeout=45000); pg.wait_for_timeout(2500)
        except Exception as e:
            print(name,'fail',e); continue
        items=pg.evaluate(JS)
        cnt=collections.Counter(); ex={}
        for it in items:
            for kind in ('col','bg'):
                c=parse(it[kind])
                if not c or c[3]<0.5: continue
                s,l=sat(*c[:3])
                if s>0.25 and 0.08<l<0.92:
                    key=(kind,'#%02x%02x%02x'%c[:3])
                    area=it['w']*it['h'] if kind=='bg' else 1
                    cnt[key]+=area
                    ex.setdefault(key,(it['tag'],it['cls'],it['t']))
        res[name]=[(k,v,ex[k]) for k,v in cnt.most_common(12)]
        pg.close()
    br.close()
for n,v in res.items():
    print('==',n)
    for k,a,e in v: print(k,a,e)
