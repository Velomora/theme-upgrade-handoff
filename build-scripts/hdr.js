() => {
  const h = document.querySelector('.vm-header'); if (!h) return 'no header';
  const r = e => { if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.right), Math.round(b.width)]; };
  const logo = h.querySelector('.vm-header__logo');
  const icons = [...h.querySelectorAll('.vm-header__icons a, .vm-header__icons button, .vm-header__actions a, .vm-header__actions button, .vm-header__icon')].filter(e => e.getBoundingClientRect().width > 0);
  const burger = h.querySelector('.vm-header__burger, .vm-header__menu-toggle, [data-vm-menu-toggle], .vm-header__toggle');
  const il = Math.min(...icons.map(e => e.getBoundingClientRect().left));
  const lr = logo.getBoundingClientRect();
  const img = logo.querySelector('img');
  return JSON.stringify({ vw: document.documentElement.clientWidth, logo: r(logo), img: r(img), imgH: img && Math.round(img.getBoundingClientRect().height), burger: r(burger), icons: icons.map(r), gapLogoIcons: il - Math.round(lr.right), cls: logo.className });
}
