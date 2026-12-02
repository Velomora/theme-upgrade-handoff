"""One-off patch of build.py: tools CSS link on /pages/*, more placeholder fills. (Kept so the change is traceable.)"""
import pathlib
p = pathlib.Path(__file__).parent / "build.py"
s = p.read_text(encoding="utf8")

# (a) tools css on /pages/*
old = "(f'<link rel=\"stylesheet\" href=\"/assets/css/sk-layout.css?v={ver}\">\\n' if LAYOUT_EDITOR else '')),"
if "sk-tools.css" not in s:
    assert s.count(old) == 1, s.count(old)
    new = "(f'<link rel=\"stylesheet\" href=\"/assets/css/sk-tools.css?v={ver}\">\\n' if u.startswith('/pages/') else '') + " + old
    s = s.replace(old, new)

# (b) more placeholders
anchor = '    if page_key.startswith("/blogs/"):                               # blog: one photo per article'
if "tools / info pages: reuse existing photos" not in s:
    assert s.count(anchor) == 1
    add = '''    # tools / info pages: reuse existing photos
    if page_key == "/pages/bra-size-calculator":                      # measuring figure: a clean torso photo, the two bands sit on bust and underbust
        for ill in body.xpath('.//div[contains(@class,"vm-bracalc__illustration")]'):
            ill.set("style", "--vm-bust-y: 43%; --vm-underbust-y: 52%;")
            for im in ill.xpath('.//img[@data-slot]'):
                _set(im, _pp("sc3"), 1400, 1750)
    if page_key == "/pages/about-velomora":
        for im in body.xpath('.//section[contains(@class,"vm-pagehero")]//img[@data-slot]'):
            for src in im.xpath('ancestor::picture[1]/source'):
                src.getparent().remove(src)
            _set(im, "/assets/img/about-hero.jpg", 2400, 1053)
        for im in body.xpath('.//div[contains(@class,"vm-imgtext__media")]//img[@data-slot]'):
            _set(im, "/assets/img/about-story.jpg", 1400, 1477)
    if page_key == "/pages/news-articles":
        for im in body.xpath('.//div[contains(@class,"vm-imgtext__media")]//img[@data-slot]'):
            _set(im, "/assets/img/news-feature.jpg", 800, 1200)
    if page_key == "/pages/reviews":                                  # review pop-up (opens on click, filled from the clicked review)
        for im in body.xpath('.//div[contains(@class,"vr-m")]//img[@data-slot]'):
            _set(im, _pp("bra1"), 800, 1000)
    for im in body.xpath('.//a[contains(@class,"vm-hero__chip")]//img[@data-slot]'):   # home hero chips without a product link
        _set(im, "/assets/img/card-bodysuit.jpg", 1200, 1500)
'''
    s = s.replace(anchor, add + anchor)
p.write_text(s, encoding="utf8")
print("patched")
