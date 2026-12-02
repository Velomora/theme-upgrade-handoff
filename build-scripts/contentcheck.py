"""Compare visible text of the live page (raw) with the skeleton page, main + header + footer."""
import os, re, sys
from lxml import html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
def norm(el):
    for bad in el.xpath('.//script|.//style|.//noscript|.//template'):
        bad.getparent().remove(bad)
    t=' '.join(el.text_content().split())
    return t
diff=[]; n=0
for u in build.all_urls():
    fn=os.path.join(build.RAW, build.slug(u.replace('?','_')))
    if not os.path.exists(fn): continue
    outf,_=build.out_path(u)
    dest=os.path.join(build.SITE,outf)
    if not os.path.exists(dest): continue
    a=H.fromstring(open(fn,encoding='utf8').read()); b=H.fromstring(open(dest,encoding='utf8').read())
    ma=a.xpath('//*[@id="MainContent"]'); mb=b.xpath('//*[@id="MainContent"]')
    if not ma or not mb: diff.append((u,'no main')); continue
    ta,tb=norm(ma[0]),norm(mb[0])
    n+=1
    if ta!=tb:
        # report first divergence
        i=next((k for k,(x,y) in enumerate(zip(ta,tb)) if x!=y), min(len(ta),len(tb)))
        diff.append((u,len(ta),len(tb),ta[max(0,i-40):i+60],tb[max(0,i-40):i+60]))
print('checked',n,'pages; differing:',len(diff))
for d in diff[:12]: print(d)
