/* Velomora design skeleton: static stand-ins for the things Shopify does on the live site.
   Cart is a localStorage demo only; nothing is sent anywhere. */
(function () {
  'use strict';
  var KEY = 'vmSkCart';

  /* ---- network stubs so the theme JS never leaves the skeleton ---- */
  var realFetch = window.fetch ? window.fetch.bind(window) : null;
  window.fetch = function (url, opts) {
    var u = typeof url === 'string' ? url : (url && url.url) || '';
    if (/\/search\/suggest|\/cart|[?&]sections=|\/recommendations/.test(u)) {
      return Promise.resolve(new Response('{}', { status: 200, headers: { 'Content-Type': 'application/json' } }));
    }
    return realFetch ? realFetch(url, opts) : Promise.reject(new Error('offline'));
  };

  /* ---- cart demo ---- */
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(c) { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} }
  function num(t) { var m = (t || '').replace(/,/g, '').match(/₹\s*([\d.]+)/); return m ? parseFloat(m[1]) : 0; }
  function money(n) { return '₹' + new Intl.NumberFormat('en-IN', { maximumFractionDigits: 0 }).format(n); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function drawer() { return document.getElementById('VmCartDrawer'); }
  function open() { var d = drawer(); if (!d) return; d.classList.add('is-open'); d.setAttribute('aria-hidden', 'false'); document.body.classList.add('vm-lock'); }
  function close() { var d = drawer(); if (!d) return; d.classList.remove('is-open'); d.setAttribute('aria-hidden', 'true'); document.body.classList.remove('vm-lock'); }

  function render() {
    var c = load(), d = drawer();
    var count = c.reduce(function (n, i) { return n + i.q; }, 0);
    document.querySelectorAll('.vm-header__count,[data-vm-cart-count]').forEach(function (e) { e.textContent = count; e.setAttribute('data-count', count); });
    if (!d) return;
    var box = d.querySelector('.vm-drawer__items');
    if (!box) return;
    if (!c.length) { box.innerHTML = '<div class="vm-drawer__empty">Nothing here yet. Your secret\'s safe with us.</div>'; }
    else {
      box.innerHTML = c.map(function (i, idx) {
        return '<div class="vm-drawer__item"><img src="' + esc(i.img) + '" alt="" width="88" height="110">' +
          '<div class="vm-drawer__iteminfo"><a class="vm-drawer__itemname" href="' + esc(i.url) + '">' + esc(i.name) + '</a>' +
          (i.variant ? '<div class="vm-drawer__itemmeta">' + esc(i.variant) + '</div>' : '') +
          '<div class="vm-drawer__controls"><div class="vm-drawer__qty"><button type="button" data-sk-minus="' + idx + '" aria-label="Decrease">−</button>' +
          '<span class="vm-drawer__qtynum">' + i.q + '</span><button type="button" data-sk-plus="' + idx + '" aria-label="Increase">+</button></div>' +
          '<button type="button" class="vm-drawer__remove" data-sk-remove="' + idx + '">Remove</button></div></div>' +
          '<div class="vm-drawer__linetotal">' + money(i.price * i.q) + '</div></div>';
      }).join('');
    }
    var sub = d.querySelector('.vm-drawer__subtotal strong');
    if (sub) sub.textContent = money(c.reduce(function (n, i) { return n + i.price * i.q; }, 0));
    if (window.skDrawerExtras) window.skDrawerExtras(c);        /* recommendations, bag count in the title, checkout enabled (sk-cards.js) */
  }

  function add(item) {
    var c = load(), f = c.filter(function (i) { return i.name === item.name && i.variant === item.variant; })[0];
    if (f) f.q += item.q; else c.push(item);
    save(c); render(); open();
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    var cartBtn = t.closest && t.closest('.vm-header__cart button');
    if (cartBtn) { e.preventDefault(); open(); return; }
    if (t.closest && (t.closest('[data-vm-cart-close]') || t.closest('.vm-drawer__head .vm-iconbtn'))) { close(); return; }
    var m = t.closest && t.closest('[data-sk-minus],[data-sk-plus],[data-sk-remove]');
    if (m) {
      var c = load(), idx;
      if (m.hasAttribute('data-sk-minus')) { idx = +m.getAttribute('data-sk-minus'); c[idx].q = Math.max(1, c[idx].q - 1); }
      else if (m.hasAttribute('data-sk-plus')) { idx = +m.getAttribute('data-sk-plus'); c[idx].q += 1; }
      else { idx = +m.getAttribute('data-sk-remove'); c.splice(idx, 1); }
      save(c); render(); return;
    }
    var a = t.closest && t.closest('a[href="#"]');
    if (a) e.preventDefault();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f || f.tagName !== 'FORM') return;
    if (f.matches('.vm-buy__form,.vm-sr-checkout')) {
      e.preventDefault();
      var root = f.closest('.vm-buy') || document;
      var title = (root.querySelector('.vm-buy__title') || {}).textContent || document.title;
      var price = num((root.querySelector('.vm-buy__pricerow') || {}).textContent);
      var sel = root.querySelector('.vm-option__btn.is-selected');
      var q = +((root.querySelector('.vm-qty__num') || {}).textContent || 1) || 1;
      var im = document.querySelector('.vm-gallery__slide.is-active img,.vm-gallery__slide img');
      add({ name: title.trim(), price: price, variant: sel ? sel.textContent.trim() : '', q: q, img: im ? im.src : '', url: location.pathname });
      return;
    }
    if (f.matches('.vm-pcard__add')) {
      e.preventDefault();
      if (window.skQuickAdd) { window.skQuickAdd(f); return; }
      var card = f.closest('.vm-pcard');
      var nm = (card.querySelector('.vm-pcard__name') || {}).textContent || '';
      var pi = card.querySelector('img');
      var link = card.querySelector('a');
      add({ name: nm.trim(), price: num((card.querySelector('.vm-pcard__price') || {}).textContent), variant: '', q: 1, img: pi ? pi.src : '', url: link ? link.getAttribute('href') : '#' });
      return;
    }
    if (f.matches('[role=search],form[action*="/search"]')) { e.preventDefault(); return; }
    e.preventDefault();
  }, true);

  /* ---- quiet reveal on scroll (skipped when the visitor prefers reduced motion) ---- */
  if (window.IntersectionObserver && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('is-in'); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.querySelectorAll('main > .shopify-section').forEach(function (s, i) {
      if (i === 0) return;
      s.setAttribute('data-sk-reveal', '');
      io.observe(s);
    });
  }

  window.skCartAdd = add;
  window.skRender = render;
  render();
})();
