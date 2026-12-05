/* Velomora design skeleton: product cards (photo slider, colour dots), quick shop with every option, cart drawer recommendations.
   Static demo: nothing is sent anywhere; the cart is the localStorage demo in skeleton.js. Data comes from window.skCards (build.py). */
(function () {
  'use strict';
  var CARDS = window.skCards || {};
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function money(n) { return '₹' + new Intl.NumberFormat('en-IN', { maximumFractionDigits: 0 }).format(n); }
  function colourOpt(p) { var o = null; (p.options || []).forEach(function (x) { if (!o && x.colour) o = x; }); return o; }

  /* ---------- photo slider on every card ---------- */
  function track(card) { return card.querySelector('.sk-cs__track'); }
  function paintBar(media) {
    var tr = media.querySelector('.sk-cs__track'); if (!tr) return;
    var n = tr.children.length, w = tr.clientWidth || 1;
    var i = Math.max(0, Math.min(n - 1, Math.round(tr.scrollLeft / w)));
    media.style.setProperty('--sk-cs-w', (100 / n) + '%');
    media.style.setProperty('--sk-cs-x', (i * 100) + '%');
  }
  function go(media, dir) {
    var tr = media.querySelector('.sk-cs__track'); if (!tr) return;
    var w = tr.clientWidth, max = tr.scrollWidth - w - 2;
    if (dir > 0 && tr.scrollLeft >= max) tr.scrollTo({ left: 0 });
    else if (dir < 0 && tr.scrollLeft <= 2) tr.scrollTo({ left: tr.scrollWidth });
    else tr.scrollBy({ left: dir * w });
  }
  [].forEach.call(document.querySelectorAll('.vm-pcard__media[data-sk-cs]'), function (m) {
    paintBar(m);
    var tr = m.querySelector('.sk-cs__track'), t = null;
    tr.addEventListener('scroll', function () { window.requestAnimationFrame(function () { paintBar(m); }); }, { passive: true });
  });
  window.addEventListener('resize', function () { [].forEach.call(document.querySelectorAll('.vm-pcard__media[data-sk-cs]'), paintBar); });

  /* ---------- v1.3: the quick-add circle is an icon only, so give it a name screen readers can say ---------- */
  /* Port: put the same aria-label on the button in the card snippet, e.g. aria-label="Add to bag: {{ product.title | escape }}" */
  [].forEach.call(document.querySelectorAll('.vm-pcard__add button'), function (b) {
    if (b.getAttribute('aria-label') || b.textContent.trim()) return;
    var card = b.closest('.vm-pcard'), n = card && card.querySelector('.vm-pcard__name');
    b.setAttribute('aria-label', 'Add to bag' + (n ? ': ' + n.textContent.trim() : ''));
  });

  function setSet(card, urls) {
    var tr = track(card); if (!tr || !urls || !urls.length) return;
    var href = (tr.querySelector('a') || {}).getAttribute ? tr.querySelector('a').getAttribute('href') : '#';
    var alt = (tr.querySelector('img') || {}).alt || '';
    tr.style.scrollBehavior = 'auto';
    tr.innerHTML = urls.map(function (u, i) {
      return '<a class="sk-cs__slide" href="' + esc(href) + '" tabindex="-1"' + (i ? ' aria-hidden="true"' : '') + '><img src="' + esc(u) + '" alt="' + (i ? '' : esc(alt)) + '" width="800" height="1000"' + (i ? ' loading="lazy" decoding="async"' : '') + '></a>';
    }).join('');
    tr.scrollLeft = 0; tr.style.scrollBehavior = '';
    var m = card.querySelector('.vm-pcard__media'); paintBar(m);
    [].forEach.call(m.querySelectorAll('.sk-cs__btn'), function (b) { b.style.display = urls.length > 1 ? '' : 'none'; });
  }


  /* ---------- mouse drag on the card photos (touch and trackpads already scroll) ---------- */
  (function mouseDrag() {
    var drag = null, moved = false;
    document.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      var tr = e.target.closest && e.target.closest('.sk-cs__track'); if (!tr) return;
      drag = { tr: tr, x: e.clientX, l: tr.scrollLeft }; moved = false;
      tr.style.scrollSnapType = 'none'; tr.style.scrollBehavior = 'auto';
    });
    window.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x;
      if (!moved && Math.abs(dx) > 5) { moved = true; drag.tr.classList.add('is-drag'); }
      if (moved) drag.tr.scrollLeft = drag.l - dx;
    });
    window.addEventListener('pointerup', function () {
      if (!drag) return;
      var tr = drag.tr, was = moved; drag = null;
      tr.classList.remove('is-drag'); tr.style.scrollSnapType = ''; tr.style.scrollBehavior = '';
      if (was) { var w = tr.clientWidth; tr.scrollTo({ left: Math.round(tr.scrollLeft / w) * w }); setTimeout(function () { moved = false; }, 60); }
    });
    document.addEventListener('click', function (e) { if (moved && e.target.closest && e.target.closest('.sk-cs__track')) { e.preventDefault(); e.stopPropagation(); } }, true);
  })();

  /* ---------- colour dots ---------- */
  function setColour(card, value) {
    var h = card.getAttribute('data-sk-h'), p = CARDS[h] || {};
    card.setAttribute('data-sk-colour', value);
    [].forEach.call(card.querySelectorAll('.sk-sw'), function (b) {
      var on = b.getAttribute('data-c') === value;
      b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var nm = card.querySelector('.sk-sw__name'); if (nm) nm.textContent = value.charAt(0) + value.slice(1).toLowerCase();
    var set = (p.colours || {})[String(value).toUpperCase()] || p.imgs;
    if (set && set.length) setSet(card, set);
  }

  document.addEventListener('click', function (e) {
    var arrow = e.target.closest && e.target.closest('.sk-cs__btn');
    if (arrow) { e.preventDefault(); e.stopPropagation(); go(arrow.closest('.vm-pcard__media'), arrow.classList.contains('sk-cs__next') ? 1 : -1); return; }
    var sw = e.target.closest && e.target.closest('.sk-sw');
    if (sw) { e.preventDefault(); e.stopPropagation(); setColour(sw.closest('.vm-pcard'), sw.getAttribute('data-c')); }
  }, true);

  /* ---------- quick shop ---------- */
  var sheet = null, state = null;
  function closeSheet() { if (sheet) { sheet.remove(); sheet = null; state = null; document.documentElement.classList.remove('sk-qs-open'); } }
  function missing() { var m = null; state.p.options.forEach(function (o) { if (!m && !state.sel[o.name]) m = o; }); return m; }
  function variantName() { return state.p.options.map(function (o) { return state.sel[o.name]; }).filter(Boolean).join(' / '); }
  function curImg() {
    var p = state.p, c = state.colour;
    var set = (c && (p.colours || {})[String(c).toUpperCase()]) || p.imgs;
    return (set && set[0]) || '';
  }
  function paintSheet() {
    var p = state.p, m = missing();
    sheet.querySelector('.sk-qs__media img').src = curImg();
    sheet.querySelectorAll('.sk-qs__opt').forEach(function (box) {
      var name = box.getAttribute('data-n');
      box.querySelector('.sk-qs__lab b').textContent = state.sel[name] || '';
      box.querySelectorAll('.sk-qs__chip').forEach(function (b) { b.classList.toggle('is-on', b.getAttribute('data-v') === state.sel[name]); });
    });
    var add = sheet.querySelector('.sk-qs__add');
    add.disabled = !!m;
    add.textContent = m ? 'Select ' + m.name.toLowerCase() : 'Add to bag · ' + money(p.price);
  }
  function openSheet(handle, card, pre) {
    var p = CARDS[handle]; if (!p) return;
    closeSheet();
    var co = colourOpt(p);
    var sel = {};
    (p.options || []).forEach(function (o) { if (o.values.length === 1) sel[o.name] = o.values[0]; });
    var colour = null;
    if (co) { colour = (card && card.getAttribute('data-sk-colour')) || p.defaultColour || co.values[0]; sel[co.name] = colour; }
    if (pre) (p.options || []).forEach(function (o) {                              /* start from what the product page / sticky bar already has chosen */
      var want = null;
      Object.keys(pre).forEach(function (k) { if (String(k).trim().toLowerCase() === String(o.name).trim().toLowerCase()) want = pre[k]; });
      if (want == null) return;
      o.values.forEach(function (v) { if (String(v).trim().toLowerCase() === String(want).trim().toLowerCase()) { sel[o.name] = v; if (o.colour) colour = v; } });
    });
    state = { h: handle, p: p, sel: sel, colour: colour };
    var opts = (p.options || []).map(function (o) {
      var chips = o.values.map(function (v) {
        if (o.colour) return '<button type="button" class="sk-qs__chip sk-qs__chip--c" data-v="' + esc(v) + '" title="' + esc(v) + '" aria-label="' + esc(v) + '" style="background:' + esc((o.hex || {})[v] || '#cfc9c2') + '"></button>';
        return '<button type="button" class="sk-qs__chip" data-v="' + esc(v) + '">' + esc(v) + '</button>';
      }).join('');
      return '<div class="sk-qs__opt" data-n="' + esc(o.name) + '"><div class="sk-qs__lab">' + esc(o.name) + ' <b></b></div><div class="sk-qs__chips">' + chips + '</div></div>';
    }).join('');
    sheet = document.createElement('div');
    sheet.className = 'sk-qs'; sheet.setAttribute('role', 'dialog'); sheet.setAttribute('aria-modal', 'true'); sheet.setAttribute('aria-label', 'Quick shop');
    sheet.innerHTML = '<button type="button" class="sk-qs__overlay" aria-label="Close"></button><div class="sk-qs__panel">' +
      '<button type="button" class="sk-qs__x" aria-label="Close">×</button>' +
      '<div class="sk-qs__media"><img src="" alt="" width="800" height="1000"></div>' +
      '<div class="sk-qs__head"><p class="sk-qs__name">' + esc(p.name) + '</p><p class="sk-qs__price">' + money(p.price) + (p.compare > p.price ? '<s>' + money(p.compare) + '</s>' : '') + '</p></div>' +
      '<div class="sk-qs__opts">' + opts + '</div>' +
      '<div class="sk-qs__foot"><button type="button" class="sk-qs__add" disabled>Select</button><a class="sk-qs__more" href="' + esc(p.url) + '">View full details</a></div></div>';
    document.body.appendChild(sheet);
    document.documentElement.classList.add('sk-qs-open');
    sheet.addEventListener('click', function (e) {
      if (e.target.closest('.sk-qs__overlay') || e.target.closest('.sk-qs__x')) { closeSheet(); return; }
      var chip = e.target.closest('.sk-qs__chip');
      if (chip) {
        var box = chip.closest('.sk-qs__opt'), name = box.getAttribute('data-n'), v = chip.getAttribute('data-v');
        state.sel[name] = v;
        var o = p.options.filter(function (x) { return x.name === name; })[0];
        if (o && o.colour) { state.colour = v; if (card) setColour(card, v); }
        paintSheet(); return;
      }
      if (e.target.closest('.sk-qs__add') && !missing()) {
        var item = { name: p.name, price: p.price, variant: variantName(), q: 1, img: curImg(), url: p.url };
        closeSheet(); window.skCartAdd(item);
      }
    });
    paintSheet();
    var first = sheet.querySelector('.sk-qs__chip:not(.is-on)') || sheet.querySelector('.sk-qs__x'); if (first) first.focus({ preventScroll: true });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet) { e.stopPropagation(); closeSheet(); } }, true);

  /* the small square on every card photo opens the quick shop (skeleton.js calls this on submit) */
  window.skQuickAdd = function (form) {
    var card = form.closest('.vm-pcard'); if (!card) return;
    openSheet(card.getAttribute('data-sk-h'), card);
  };
  window.skOpenQuickShop = function (handle, pre) { openSheet(handle, null, pre); };

  /* ---------- cart drawer: complete the look ---------- */
  var ORDER = ['strapless-adhesive-bra', 'breast-uplift', 'medical-grade-nipple-cover', 'boob-tapes', 'womens-tummy-butt-lifting-bodysuit', 'double-side-adhesive-boob-tape',
    'bio-glue-silicone-nipple-cover', 'butterfly-lace-up-stick-on-bra', 'all-in-one-sculpt-bodysuit-detachable-straps', 'women-body-shaper-camisole', 'shapewear-kit-bundle', 'bridal-confidence-kit', 'one-seam-shaping-fleece-legging-brown-color'];
  var FAM = {
    bra: ['strapless-adhesive-bra', 'butterfly-lace-up-stick-on-bra', 'breast-uplift'],
    covers: ['medical-grade-nipple-cover', 'bio-glue-silicone-nipple-cover'],
    tape: ['boob-tapes', 'double-side-adhesive-boob-tape'],
    shape: ['womens-tummy-butt-lifting-bodysuit', 'all-in-one-sculpt-bodysuit-detachable-straps', 'women-body-shaper-camisole', 'one-seam-shaping-fleece-legging-brown-color'],
    kit: ['shapewear-kit-bundle', 'bridal-confidence-kit']
  };
  function famOf(h) { for (var f in FAM) if (FAM[f].indexOf(h) > -1) return f; return ''; }
  function handleOfUrl(u) { var m = String(u || '').match(/\/products\/([^/?#]+)/); return m ? m[1] : ''; }
  window.skDrawerExtras = function (cart) {
    var d = document.getElementById('VmCartDrawer'); if (!d) return;
    var box = d.querySelector('.vm-drawer__items'); if (!box) return;
    var inCart = {}, fams = {};
    cart.forEach(function (i) { var h = handleOfUrl(i.url); if (h) { inCart[h] = 1; fams[famOf(h)] = 1; } });
    var list = [];
    ['bra', 'covers', 'tape', 'shape', 'kit'].forEach(function (f) {                  /* first: one piece from each family that is not in the bag yet */
      if (fams[f]) return;
      for (var k = 0; k < ORDER.length; k++) { var h = ORDER[k]; if (famOf(h) === f && !inCart[h] && list.indexOf(h) < 0) { list.push(h); break; } }
    });
    ORDER.forEach(function (h) { if (!inCart[h] && list.indexOf(h) < 0) list.push(h); });
    list = list.slice(0, cart.length ? 3 : 4);
    if (!cart.length) box.innerHTML = '<div class="vm-drawer__empty sk-empty"><div class="sk-empty__t">Your bag is empty</div><p class="sk-empty__p">Nothing here yet. Your secret’s safe with us.</p><a class="sk-empty__a" href="/collections/all">Shop all</a></div>';
    var rows = list.map(function (h) {
      var p = CARDS[h]; if (!p) return '';
      return '<div class="sk-recs__row"><a href="' + esc(p.url) + '"><img src="' + esc(p.imgs[0]) + '" alt="" width="64" height="80" loading="lazy"></a>' +
        '<div><a class="sk-recs__name" href="' + esc(p.url) + '">' + esc(p.name) + '</a><div class="sk-recs__price">' + money(p.price) + (p.compare > p.price ? '<s>' + money(p.compare) + '</s>' : '') + '</div></div>' +
        '<button type="button" class="sk-recs__add" data-sk-rec="' + esc(h) + '">Add</button></div>';
    }).join('');
    if (rows) {
      var wrap = document.createElement('div'); wrap.className = 'sk-recs';
      wrap.innerHTML = '<p class="sk-recs__t">' + (cart.length ? 'Complete the look' : 'Start with these') + '</p><p class="sk-recs__s">' + (cart.length ? 'Pieces that go with what is in your bag.' : 'Our most-loved pieces.') + '</p>' + rows;
      box.appendChild(wrap);
    }
    var count = cart.reduce(function (n, i) { return n + i.q; }, 0);
    var title = d.querySelector('.vm-drawer__title'); if (title) title.textContent = count ? 'Your bag (' + count + ')' : 'Your bag';
    var chk = d.querySelector('.vm-drawer__foot button[name="checkout"]'); if (chk) chk.disabled = !count;
  };
  document.addEventListener('click', function (e) {
    var r = e.target.closest && e.target.closest('[data-sk-rec]');
    if (r) { e.preventDefault(); openSheet(r.getAttribute('data-sk-rec'), null); }
  });
  if (window.skRender) window.skRender();      /* first paint of the drawer with its recommendations */
})();
