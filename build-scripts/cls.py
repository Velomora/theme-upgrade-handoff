import sys,collections
from lxml import html as H
doc=H.fromstring(open(sys.argv[1],encoding='utf8').read())
main=doc.xpath('//*[@id="MainContent"]')[0]
depth=int(sys.argv[2]) if len(sys.argv)>2 else 3
def walk(el,d,out):
    if not isinstance(el.tag,str) or el.tag in('script','style','svg','path','noscript','img'): return
    c='.'.join((el.get('class') or '').split()[:3])
    out.append('  '*d+f'{el.tag}{"."+c if c else ""} {(el.text or "").strip()[:40]}')
    if d<depth:
        seen=collections.Counter()
        for k in el:
            key=(k.tag,k.get('class'))
            seen[key]+=1
            if seen[key]<=2: walk(k,d+1,out)
out=[];walk(main,0,out);print('\n'.join(out[:90]))
