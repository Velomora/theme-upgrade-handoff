() => {
  const buy = document.querySelector('.vm-buy'), r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom)]; };
  const atc = document.querySelector('.vm-buy [data-vm-atc-btn]'), bn = document.querySelector('.vm-buynow');
  return JSON.stringify({ sy: Math.round(scrollY), vh: innerHeight, buy: r(buy), inner: [Math.round(buy.scrollTop), buy.scrollHeight, buy.clientHeight], atc: r(atc), buyNow: r(bn), cnt: document.querySelector('.sk-gcount').textContent, ovf: document.documentElement.scrollWidth - innerWidth });
}
