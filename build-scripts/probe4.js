() => {
  const play = document.querySelector('.vm-buy [data-slot]') ;
  const imgs = [...document.querySelectorAll('.vm-buy img.vm-ph-video, .vm-buy img[data-slot]')];
  const r = [];
  const first = imgs.find(i => /video/i.test(i.alt || '') || /video/i.test(i.className)) || imgs[imgs.length - 1];
  let e = first; const chain = [];
  for (let k = 0; k < 7 && e; k++, e = e.parentElement) { const s = getComputedStyle(e), b = e.getBoundingClientRect(); chain.push(e.tagName.toLowerCase() + '.' + (typeof e.className === 'string' ? e.className : '').slice(0, 44) + ' ' + Math.round(b.left) + '..' + Math.round(b.right) + ' pos=' + s.position + ' ov=' + s.overflowX); }
  const arrows = [...document.querySelectorAll('.vm-buy button')].filter(b => /prev|next|scroll|arrow/i.test((b.className + b.getAttribute('aria-label') + Object.keys(b.dataset).join(' '))));
  for (const a of arrows) { const b = a.getBoundingClientRect(), s = getComputedStyle(a); r.push('ARROW ' + a.className.slice(0, 40) + ' ' + Math.round(b.left) + '..' + Math.round(b.right) + ' pos=' + s.position + ' left=' + s.left + ' right=' + s.right + ' parent=' + a.parentElement.className.slice(0, 40)); }
  return chain.join('\n') + '\n' + r.join('\n');
}
