() => {
  const r = [];
  const sec = document.querySelector('[id$="__attributes"] section');
  const walk = (e, d) => {
    if (d > 5) return;
    const c = getComputedStyle(e), b = e.getBoundingClientRect();
    const cn = (typeof e.className === 'string') ? e.className : '';
    r.push('  '.repeat(d) + e.tagName.toLowerCase() + '.' + cn.slice(0, 40) + ' L' + Math.round(b.left) + ' W' + Math.round(b.width) + ' disp=' + c.display + ' jc=' + c.justifyContent + ' pad=' + c.paddingLeft + '/' + c.paddingRight + ' mar=' + c.marginLeft + '/' + c.marginRight + ' gap=' + c.gap + ' mw=' + c.maxWidth);
    for (const k of e.children) walk(k, d + 1);
  };
  walk(sec, 0);
  const m = document.querySelector('main'); const f = document.querySelector('.shopify-section-group-footer-group');
  const cc = e => { const s = getComputedStyle(e); return [s.marginTop, s.marginBottom, s.paddingTop, s.paddingBottom].join('/'); };
  r.push('main ' + cc(m) + ' | footerGroup ' + (f && cc(f)) + ' | footer first ' + (f && cc(f.firstElementChild)) + ' | last main section ' + cc(document.querySelector('main>.shopify-section:last-child')));
  return r.slice(0, 30).join('\n');
}
