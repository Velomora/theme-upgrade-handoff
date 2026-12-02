"""Take the pink / peach out: ivory page, oat and stone bands, greige placeholders, walnut accent.
Structure unchanged. Run once: python -I -X utf8 neutral.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
css = os.path.join(os.path.dirname(HERE), "site", "assets", "css", "skims.css")
s = open(css, encoding="utf8").read()
if "NEUTRAL-PATCH" in s:
    raise SystemExit("already neutral")

pairs = [
    # page, bands, lines
    ("#fbf7f3", "#faf8f4"), ("#f5ece4", "#f3efe7"), ("#f5e7de", "#efe9de"), ("#ede1d4", "#e6dfd2"),
    ("#f0d5bc", "#e8dfcf"), ("#e8ddd2", "#e6e0d6"), ("#d9cbbd", "#d6cfc3"),
    # photo wells (were peach)
    ("#ecdccd", "#e4ddd0"),
    # ink and accent (were rosy browns)
    ("#2b1b1a", "#2a2722"), ("#6e5350", "#625c52"), ("#8f7c74", "#8a8378"),
    ("#9c5f55", "#7b5e48"), ("#7e4a41", "#5f4635"), ("#a63d30", "#b3261e"),
    # translucent
    ("rgba(251,247,243,.96)", "rgba(250,248,244,.96)"), ("rgba(43,27,26,.30)", "rgba(30,27,22,.32)"),
    ("rgba(43,27,26,.4)", "rgba(30,27,22,.4)"), ("rgba(43,27,26,.18)", "rgba(30,27,22,.18)"),
]
for a, b in pairs:
    s = s.replace(a, b)
s += "\n/* NEUTRAL-PATCH: no pink or peach anywhere; warmth comes from ivory, oat and stone only */\n"
open(css, "w", encoding="utf8").write(s)

bp = os.path.join(HERE, "build.py")
t = open(bp, encoding="utf8").read()
t = t.replace('TONES = ["#EBD3BD", "#E5C9AF", "#F1DFCF", "#E2BFA0", "#EEDACA", "#E8CDB4"]',
              'TONES = ["#E6DFD2", "#DDD4C4", "#EBE6DB", "#D5CAB8", "#E9E2D5", "#E0D7C8"]')
t = t.replace("#9c5f55", "#7b6a58").replace('fill="#7a5242"', 'fill="#6b6254"')
open(bp, "w", encoding="utf8").write(t)
print("neutral applied")
