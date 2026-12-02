"""Hover animation check: tablet with a mouse (sweep) and desktop (underline redraw). python -X utf8 hover_test.py"""
from playwright.sync_api import sync_playwright
from PIL import Image
import json
files=[]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    # tablet portrait with a mouse
    pg = b.new_page(viewport={"width": 820, "height": 1180}); pg.goto("http://localhost:4361/", wait_until="load"); pg.add_style_tag(content=".sk-lay-toggle{display:none !important}"); pg.wait_for_timeout(900)
    box = pg.evaluate("(()=>{const b=document.querySelector('.vm-hero__ctas').getBoundingClientRect(); return [b.left,b.top,b.width,b.height]})()")
    clip = {"x": 0, "y": box[1] - 20, "width": 820, "height": 250}
    pg.screenshot(path="_shots/resp/hov_a0.jpg", clip=clip, type="jpeg", quality=82)
    pg.hover(".vm-hero__ctas .vm-btn--accent"); pg.wait_for_timeout(800)
    st = pg.evaluate("(()=>{const e=document.querySelector('.vm-hero__ctas .vm-btn--accent'); return [getComputedStyle(e,'::before').transform, getComputedStyle(e).color]})()")
    pg.screenshot(path="_shots/resp/hov_a1.jpg", clip=clip, type="jpeg", quality=82)
    pg.hover(".vm-hero__ctas .vm-btn--secondary"); pg.wait_for_timeout(800)
    st2 = pg.evaluate("(()=>{const e=document.querySelector('.vm-hero__ctas .vm-btn--secondary'); return [getComputedStyle(e,'::before').transform, getComputedStyle(e).color]})()")
    pg.screenshot(path="_shots/resp/hov_a2.jpg", clip=clip, type="jpeg", quality=82)
    pg.hover(".vm-hero__chip:nth-child(2)"); pg.wait_for_timeout(500)
    pg.screenshot(path="_shots/resp/hov_a3.jpg", clip={"x":0,"y":box[1]+box[3]-10,"width":820,"height":150}, type="jpeg", quality=82)
    print("accent hover", st, "secondary hover", st2)
    pg.close()
    # desktop underline
    pg = b.new_page(viewport={"width": 1440, "height": 900}); pg.goto("http://localhost:4361/", wait_until="load"); pg.add_style_tag(content=".sk-lay-toggle{display:none !important}"); pg.wait_for_timeout(900)
    pg.hover(".vm-hero__ctas .vm-btn--accent"); pg.wait_for_timeout(250)
    print("desktop anim", pg.evaluate("getComputedStyle(document.querySelector('.vm-hero__ctas .vm-btn--accent')).animationName"))
    b.close()
ims=[Image.open(f"_shots/resp/hov_a{i}.jpg") for i in range(3)]
W=ims[0].size[0]; H=sum(i.size[1] for i in ims)+16+Image.open("_shots/resp/hov_a3.jpg").size[1]+8
s=Image.new("RGB",(W,H),(200,40,40)); y=0
for i in ims+[Image.open("_shots/resp/hov_a3.jpg")]:
    s.paste(i,(0,y)); y+=i.size[1]+8
s.save("_shots/resp/hover_sheet.jpg",quality=84)
