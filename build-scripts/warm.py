"""Warm up the Skims look: cream page, warm brown-black ink, rosewood accent, nude placeholders, blush bands.
Structure stays identical. Run once: python -I -X utf8 warm.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
css = os.path.join(os.path.dirname(HERE), "site", "assets", "css", "skims.css")
s = open(css, encoding="utf8").read()
if "WARM-PATCH" in s:
    raise SystemExit("already warm")

# tokens
rep = {
    "--ink:#2d2a26; --ink-2:#2d2a26; --ink-3:#5f5a54; --mute:#8a847d;": "--ink:#2b1b1a; --ink-2:#2b1b1a; --ink-3:#6e5350; --mute:#8f7c74;",
    "--line:#e4e0db; --tint:#faf8f5; --brown:#986b58; --sale:#b3261e;": "--pearl:#fbf7f3; --line:#e8ddd2; --tint:#f5ece4; --blush:#f5e7de; --sand:#ede1d4; --malai:#f0d5bc; --brown:#9c5f55; --sale:#a63d30;",
    "--ink-1:#2d2a26; --ink-3:#5f5a54; --mauve:#8a847d;": "--ink-1:#2b1b1a; --mauve:#8f7c74;",
    "--line-1:#e4e0db; --line-2:#cfc9c2; --blush-tint:#faf8f5; --cream-0:#fff; --cream-1:#faf8f5; --cream-2:#f1eee9;": "--line-1:#e8ddd2; --line-2:#d9cbbd; --blush-tint:#f5e7de; --cream-0:#fbf7f3; --cream-1:#f5ece4; --cream-2:#ede1d4;",
    "--rosewood:#986b58; --rosewood-deep:#7a5242;": "--rosewood:#9c5f55; --rosewood-deep:#7e4a41;",
    "--surface-page:#fff; --surface-alt:#faf8f5; --surface-card:#fff; --surface-promo:#faf8f5;": "--surface-page:#fbf7f3; --surface-alt:#f5ece4; --surface-card:#fbf7f3; --surface-promo:#f5ece4;",
    "--grad-warmth:#fff;": "--grad-warmth:#fbf7f3;",
}
for a, b in rep.items():
    assert a in s, a
    s = s.replace(a, b)
# literals: white backgrounds become the cream page, grey photo wells become nude
s = s.replace("background:#fff", "background:var(--pearl)")
s = s.replace("rgba(255,255,255,.96)", "rgba(251,247,243,.96)")
s = s.replace("#e7e3de", "#ecdccd")
s = s.replace("rgba(45,42,38,.4)", "rgba(43,27,26,.4)")
s = s.replace("rgba(24,20,16,.26)", "rgba(43,27,26,.30)")
s = s.replace("border-top:1px solid var(--ink)", "border-top:1px solid var(--ink)")
s += '''

/* ===== WARM-PATCH: Skims structure, Velomora warmth ===== */
body.sk input[type=text],body.sk input[type=email],body.sk input[type=number],body.sk input[type=tel],body.sk input[type=search],body.sk select,body.sk textarea{background:#fff}
body.sk .vm-eyebrow,body.sk .vm-buy__badges .vm-badge,body.sk .vm-pcard__badge .vm-badge{color:var(--brown)}
body.sk a:hover{color:var(--rosewood-deep)}
body.sk .vm-option__btn.is-selected{background:var(--ink);border-color:var(--ink)}
body.sk .vm-prose a,body.sk .rte a{color:var(--rosewood-deep)}
body.sk .vm-header__count{background:var(--rosewood)}
/* a few blush / sand bands so the page is not only white */
body.sk .vm-story{background:var(--blush);padding:clamp(56px,8vw,112px) 0;margin-top:var(--gap)}
body.sk .vm-story>.vm-container{max-width:1100px}
body.sk .vm-story__stats{border-top-color:rgba(43,27,26,.18)}
body.sk .vm-steps{background:var(--sand);padding:clamp(48px,6vw,88px) 0}
body.sk .vm-steps .vm-card{border-top-color:var(--ink)}
body.sk .vm-trust__grid{border-color:var(--line)}
body.sk .vm-footer__newsband{background:var(--blush)}
body.sk .vm-footer .vm-footer__roundel{color:var(--ink)}
body.sk .vm-footer__giantmark svg path{fill:var(--ink) !important}
body.sk .vm-signature__grid{background:var(--tint)}
body.sk .vm-band__panel{background:var(--malai)}
body.sk .vm-pvideo__grid,body.sk .vm-imgtext__grid{background:var(--tint)}
body.sk .vm-buy__prepaid,body.sk .vm-buy__neckline{background:var(--blush)}
body.sk .vm-sticky-atc{background:rgba(251,247,243,.96)}
body.sk .vm-hero__media img{filter:none}
'''
open(css, "w", encoding="utf8").write(s)

# placeholders: nude shades instead of grey
b = os.path.join(HERE, "build.py")
t = open(b, encoding="utf8").read()
t = t.replace('TONES = ["#E7E3DE", "#DEDAD4", "#ECE9E4", "#D9D3CC", "#E9E5E0", "#E1DCD6"]',
              'TONES = ["#EBD3BD", "#E5C9AF", "#F1DFCF", "#E2BFA0", "#EEDACA", "#E8CDB4"]')
t = t.replace("#8a837b", "#9c5f55").replace('fill="#6b655f"', 'fill="#7a5242"')
open(b, "w", encoding="utf8").write(t)
print("warm applied")
