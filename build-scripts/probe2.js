() => {
  const cc = e => { const s = getComputedStyle(e); return e.tagName + '#' + (e.id || '').slice(-22) + ' mt=' + s.marginTop + ' mb=' + s.marginBottom + ' pt=' + s.paddingTop + ' pb=' + s.paddingBottom; };
  const r = [];
  const m = document.querySelector('main'); r.push(cc(m));
  const last = document.querySelector('main>.shopify-section:last-child'); r.push(cc(last));
  let n = m.nextElementSibling; for (let i = 0; i < 6 && n; i++, n = n.nextElementSibling) { r.push('next: ' + cc(n) + ' cls=' + (n.className || '').toString().slice(0, 40) + ' top=' + Math.round(n.getBoundingClientRect().top + scrollY) + ' h=' + Math.round(n.getBoundingClientRect().height)); }
  r.push('last bottom ' + Math.round(last.getBoundingClientRect().bottom + scrollY));
  return r.join('\n');
}
