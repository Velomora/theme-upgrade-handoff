() => {
  const buy = document.querySelector('.vm-buy'), r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom), Math.round(b.left), Math.round(b.right)]; };
  const slides = [...document.querySelectorAll('[data-vm-slide]')].map(s => Math.round(s.getBoundingClientRect().height));
  return JSON.stringify({ sy: Math.round(scrollY), vh: innerHeight, buy: r(buy), buyTop: buy.style.top, buyH: Math.round(buy.offsetHeight), cnt: document.querySelector('.sk-gcount').textContent, slideH: slides, cntTop: Math.round(document.querySelector('.sk-gcount').getBoundingClientRect().top), ovf: document.documentElement.scrollWidth - innerWidth });
}
