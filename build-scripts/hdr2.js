() => {
  const a = document.querySelector('.vm-header__actions');
  return [...a.children].map(e => { const c = getComputedStyle(e), b = e.getBoundingClientRect(); return e.tagName + '.' + (typeof e.className === 'string' ? e.className : '').slice(0, 60) + ' w=' + Math.round(b.width) + ' h=' + Math.round(b.height) + ' pad=' + c.padding + ' mar=' + c.margin; }).join('\n') + '\nactions gap=' + getComputedStyle(a).gap + ' inner pad=' + getComputedStyle(document.querySelector('.vm-header__inner')).padding;
}
