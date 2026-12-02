() => {
  const h = document.querySelector('.vm-header');
  const logo = h.querySelector('.vm-header__logo img').getBoundingClientRect();
  const glyphs = [...h.querySelectorAll('.vm-header__actions svg')].map(s => s.getBoundingClientRect()).filter(r => r.width > 0);
  const left = Math.min(...glyphs.map(r => r.left));
  const burger = h.querySelector('.vm-header__burger'); const bg = burger && [...burger.querySelectorAll('svg')].map(s => s.getBoundingClientRect()).filter(r => r.width > 0);
  const cw = document.documentElement.clientWidth;
  const btn = [...h.querySelectorAll('.vm-header__actions a')].map(a => Math.round(a.getBoundingClientRect().width));
  return JSON.stringify({ vw: cw, logoL: Math.round(logo.left), logoR: Math.round(logo.right), logoC: Math.round((logo.left + logo.right) / 2 - cw / 2), glyphGapR: Math.round(left - logo.right), glyphGapL: bg && bg[0] ? Math.round(logo.left - bg[0].right) : null, btn, ovf: document.documentElement.scrollWidth - cw });
}
