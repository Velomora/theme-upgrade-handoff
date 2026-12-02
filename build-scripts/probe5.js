() => {
  const o = [];
  for (const s of ['.vm-buy', '.vm-buy__body', '.vm-videos', '.vm-fbt', '.vm-fbt__title, .vm-fbt h2, .vm-fbt h3', '.vm-fbt__list, .vm-fbt__item', '.vm-attrs__group']) {
    const e = document.querySelector(s); if (!e) { o.push(s + ' none'); continue; }
    const r = e.getBoundingClientRect(), c = getComputedStyle(e);
    o.push(s.slice(0, 30) + ' ' + Math.round(r.left) + '..' + Math.round(r.right) + ' pad ' + c.paddingLeft + '/' + c.paddingRight + ' bs=' + c.boxSizing);
  }
  return o.join('\n');
}
