import sys
from lxml import html as H
doc=H.fromstring(open(sys.argv[1],encoding='utf8').read())
main=doc.xpath('//*[@id="MainContent"]')[0]
for sec in main.xpath('./div[contains(@class,"shopify-section")]|./*[@id]'):
    sid=(sec.get('id') or '')
    txt=' '.join(sec.text_content().split())
    cls=[c for c in (sec[0].get('class') or '').split()][:2] if len(sec) and isinstance(sec[0].tag,str) else []
    print('--',sid.split('__')[-1][:40], cls, len(txt),'|',txt[:110])
