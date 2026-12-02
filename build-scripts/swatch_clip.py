"""Is any colour swatch (or its selected ring) clipped by an ancestor? python -X utf8 swatch_clip.py [handle ...]"""
import sys
from playwright.sync_api import sync_playwright
handles = sys.argv[1:] or ["one-seam-shaping-fleece-legging-brown-color", "boob-tapes", "double-side-adhesive-boob-tape", "womens-tummy-butt-lifting-bodysuit", "all-in-one-sculpt-bodysuit-detachable-straps", "women-body-shaper-camisole", "butterfly-lace-up-stick-on-bra", "medical-grade-nipple-cover", "bio-glue-silicone-nipple-cover"]
JS = """()=>{
 const out=[];
 document.querySelectorAll('.vm-option__swatch').forEach((s,i)=>{
  const r=s.getBoundingClientRect(); const ring=4;           // the selected ring reaches about 4px beyond the swatch
  const want={l:r.left-ring,t:r.top-ring,r:r.right+ring,b:r.bottom+ring};
  let e=s.parentElement;
  while(e&&e!==document.documentElement){
    const c=getComputedStyle(e);
    if(c.overflowX!=='visible'||c.overflowY!=='visible'){
      const b=e.getBoundingClientRect();
      const cl=c.overflowX!=='visible'?[Math.max(0,want.l-b.left),Math.max(0,b.right-want.r)]:[0,0];
      const ct=c.overflowY!=='visible'?[Math.max(0,want.t-b.top),Math.max(0,b.bottom-want.b)]:[0,0];
      // clipped when the ring pokes outside the clip box
      const cutL=c.overflowX!=='visible'&&want.l<b.left-0.5, cutR=c.overflowX!=='visible'&&want.r>b.right+0.5;
      const cutT=c.overflowY!=='visible'&&want.t<b.top-0.5, cutB=c.overflowY!=='visible'&&want.b>b.bottom+0.5;
      if(cutL||cutR||cutT||cutB) out.push('swatch#'+i+' cut by '+e.tagName+'.'+String(e.className).split(' ')[0]+' '+(cutL?'L':'')+(cutR?'R':'')+(cutT?'T':'')+(cutB?'B':'')+' ('+c.overflowX+'/'+c.overflowY+')');
    }
    e=e.parentElement;
  }
 });
 return out;}"""
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for vw, vh, mob in ((390, 844, True), (768, 1024, True), (1024, 768, False), (1280, 720, False), (1440, 900, False), (1920, 1080, False)):
        ctx = b.new_context(viewport={"width": vw, "height": vh}, is_mobile=mob, has_touch=mob)
        for h in handles:
            pg = ctx.new_page(); pg.goto(f"http://localhost:4361/products/{h}", wait_until="load"); pg.wait_for_timeout(350)
            r = pg.evaluate(JS)
            if r: bad += 1; print(vw, h, r[:3])
            pg.close()
        ctx.close()
    b.close()
print("cases with clipping:", bad)
