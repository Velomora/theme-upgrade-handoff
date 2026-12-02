() => {
  const r = [];
  for (const sel of ['.vm-reviews', '.vm-recs', '.vm-logostrip--plain', '.vm-faq', '.vm-wwc', '.vm-pdp', '.vm-reviews>.vm-container', '.vm-recs>.vm-container']) {
    const e = document.querySelector(sel); if (!e) { r.push(sel + ' none'); continue; }
    const s = getComputedStyle(e); r.push(sel + ' pt=' + s.paddingTop + ' pb=' + s.paddingBottom + ' mt=' + s.marginTop + ' mb=' + s.marginBottom + ' h=' + Math.round(e.getBoundingClientRect().height));
  }
  return r.join('\n');
}
