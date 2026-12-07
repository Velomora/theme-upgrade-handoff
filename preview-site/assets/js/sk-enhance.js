/* Velomora design skeleton: design enhancements (quick add with size choice, gallery zoom + progress bar,
   sticky bar option label, hero loop controls). Static demo; nothing is sent anywhere. */
(function () {
  'use strict';
  var OPT = window.skOptions || {};
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function num(t) { var m = (t || '').replace(/,/g, '').match(/₹\s*([\d.]+)/); return m ? parseFloat(m[1]) : 0; }

  /* ---- quick add: choose a size (or the first choice) in a small panel over the photo ---- */
  function handleOf(card) {
    var a = card.querySelector('a[href*="/products/"]');
    var m = a && a.getAttribute('href').match(/\/products\/([^/?#]+)/);
    return m ? m[1] : '';
  }
  function pick(p) {
    if (!p || !p.options) return null;
    var s = null;
    p.options.forEach(function (o) { if (!s && /size/i.test(o.name) && o.values.length > 1) s = o; });
    if (!s) p.options.forEach(function (o) { if (!s && o.values.length > 1) s = o; });
    return s;
  }
  function closeQuick() { document.querySelectorAll('.sk-quick').forEach(function (q) { q.remove(); }); }

  window.skQuickAdd = function (form) {
    var card = form.closest('.vm-pcard');
    var o = pick(OPT[handleOf(card)]);
    var img = card.querySelector('img');
    var link = card.querySelector('a');
    var base = {
      name: ((card.querySelector('.vm-pcard__name') || {}).textContent || '').trim(),
      price: num((card.querySelector('.vm-pcard__price') || {}).textContent),
      q: 1, img: img ? img.src : '', url: link ? link.getAttribute('href') : '#'
    };
    if (!o) { base.variant = ''; window.skCartAdd(base); return; }
    closeQuick();
    var box = document.createElement('div');
    box.className = 'sk-quick';
    box.innerHTML = '<div class="sk-quick__head"><span>' + esc(o.name) + '</span><button type="button" class="sk-quick__x" aria-label="Close">×</button></div>' +
      '<div class="sk-quick__opts">' + o.values.map(function (v) { return '<button type="button" class="sk-quick__opt" data-v="' + esc(v) + '">' + esc(v) + '</button>'; }).join('') + '</div>';
    card.querySelector('.vm-pcard__media').appendChild(box);
    box.addEventListener('click', function (e) {
      var b = e.target.closest('.sk-quick__opt');
      if (b) { var item = {}; for (var k in base) item[k] = base[k]; item.variant = b.getAttribute('data-v'); box.remove(); window.skCartAdd(item); }
      else if (e.target.closest('.sk-quick__x')) box.remove();
    });
  };
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.sk-quick') && !e.target.closest('.vm-pcard__add')) closeQuick();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeQuick(); });

  /* ---- product gallery: progress bar + hover zoom ---- */
  var stage = document.querySelector('.vm-gallery__stage');
  if (stage) {
    var slides = [].slice.call(stage.querySelectorAll('.vm-gallery__slide'));
    var bar = document.createElement('div');
    bar.className = 'sk-progress';
    bar.innerHTML = '<span></span>';
    stage.appendChild(bar);
    var upd = function () {
      var i = 0;
      slides.forEach(function (s, k) { if (s.classList.contains('is-active')) i = k; });
      bar.firstChild.style.width = ((i + 1) / Math.max(1, slides.length) * 100) + '%';
    };
    upd();
    new MutationObserver(upd).observe(stage, { attributes: true, subtree: true, attributeFilter: ['class'] });
    if (window.matchMedia('(hover:hover) and (pointer:fine) and (min-width:990px)').matches) {
      stage.addEventListener('mousemove', function (e) {
        var img = stage.querySelector('.vm-gallery__slide.is-active img') || stage.querySelector('.vm-gallery__slide img');
        if (!img) return;
        var r = stage.getBoundingClientRect();
        img.style.transformOrigin = ((e.clientX - r.left) / r.width * 100) + '% ' + ((e.clientY - r.top) / r.height * 100) + '%';
        stage.classList.add('sk-zooming');
      });
      stage.addEventListener('mouseleave', function () { stage.classList.remove('sk-zooming'); });
    }
  }

  /* ---- sticky add-to-cart bar: shows the chosen options as a chip; tapping it opens the option sheet (size, colour) ---- */
  var sticky = document.querySelector('.vm-sticky-atc__row');
  if (sticky) {
    var lab = document.createElement('button');
    lab.type = 'button'; lab.className = 'sk-sticky-opt'; lab.setAttribute('aria-haspopup', 'dialog'); lab.setAttribute('aria-label', 'Choose size and colour');
    var addBtn = sticky.querySelector('[data-vm-sticky-add]');
    if (addBtn) sticky.insertBefore(lab, addBtn); else sticky.appendChild(lab);
    var groups = function () { return [].slice.call(document.querySelectorAll('.vm-buy [data-vm-option-group]')); };
    var chosen = function () {                                    /* { option name: chosen value } read from the buy box */
      var o = {};
      groups().forEach(function (g) {
        var l = g.querySelector('.vm-option__label span'), v = g.querySelector('[data-vm-option-value]');
        if (l && v) o[(l.childNodes[0] ? l.childNodes[0].textContent : '').replace(':', '').trim()] = v.textContent.trim();
      });
      return o;
    };
    var setLab = function () {
      var vals = groups().map(function (g) { var v = g.querySelector('[data-vm-option-value]'); return v ? v.textContent.trim() : ''; }).filter(Boolean);
      lab.innerHTML = '<span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
      lab.firstChild.textContent = vals.length ? vals.join(' · ') : 'Options';
      lab.hidden = !groups().length;
    };
    setLab();
    document.addEventListener('click', function (e) { if (e.target.closest('.vm-option__btn,.vm-swatch,[data-vm-option]')) setTimeout(setLab, 30); });
    lab.addEventListener('click', function () {
      var m = location.pathname.match(/\/products\/([^/?#]+)/);
      if (m && window.skOpenQuickShop) window.skOpenQuickShop(m[1], chosen());
    });
  }

  /* ---- hero loop: pause button; falls back to the poster when no video file exists ---- */
  var vid = document.querySelector('.sk-hero-video');
  var pause = document.querySelector('.sk-hero-pause');
  if (vid) {
    if (!vid.querySelector('source')) { vid.classList.add('is-missing'); if (pause) pause.hidden = true; }
    vid.addEventListener('error', function () { vid.classList.add('is-missing'); if (pause) pause.hidden = true; }, true);
    var src = vid.querySelector('source');
    if (src) src.addEventListener('error', function () { vid.classList.add('is-missing'); if (pause) pause.hidden = true; });
    if (pause) pause.addEventListener('click', function () {
      if (vid.paused) { vid.play(); pause.classList.remove('is-paused'); pause.setAttribute('aria-label', 'Pause video'); }
      else { vid.pause(); pause.classList.add('is-paused'); pause.setAttribute('aria-label', 'Play video'); }
    });
  }

  /* ---- marketplace band: endless logo slider. The logos slide past a fixed cream box; inside the box each logo shows its real brand colour (the box is a window onto a second, coloured copy of the same moving strip) ---- */
  (function marketplaceSlider() {
    var vp = document.querySelector('.vm-logostrip--band .vm-logostrip__viewport');
    if (!vp || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var track = vp.querySelector('.vm-logostrip__track');
    var firstGroup = track && track.querySelector('.vm-logostrip__group');
    if (!firstGroup) return;
    var src = firstGroup.cloneNode(true);
    src.removeAttribute('aria-hidden');
    var perGroup = src.children.length;

    var win = document.createElement('div');
    win.className = 'sk-mkt-win';
    win.setAttribute('aria-hidden', 'true');
    var wtrack = document.createElement('div');
    wtrack.className = 'vm-logostrip__track sk-mkt-wintrack';
    win.appendChild(wtrack);

    var SPEED = 62;                     /* px per second */
    var gw = 0, boxL = 0, boxW = 0, x = 0, last = null, paused = false, visible = false, running = false;

    function fill(el, n, real) {
      el.innerHTML = '';
      for (var i = 0; i < n; i++) {
        var g = src.cloneNode(true);
        if (!(real && i === 0)) g.setAttribute('aria-hidden', 'true');
        el.appendChild(g);
      }
    }
    function put(el, px) { el.style.setProperty('transform', 'translate3d(' + (-px) + 'px,0,0)', 'important'); }
    function apply() { put(track, x); put(wtrack, x + boxL); }

    function layout(keepPhase) {
      var phase = gw ? x / gw : 0;
      fill(track, 1, true);
      gw = track.firstElementChild.getBoundingClientRect().width;
      var vw = vp.clientWidth;
      var n = Math.max(2, Math.ceil(vw / gw) + 1);
      fill(track, n, true);
      fill(wtrack, n, false);
      var cells = [].slice.call(track.firstElementChild.children).map(function (c) { return c.getBoundingClientRect().width; });
      boxW = Math.round(Math.min(380, Math.max(100, Math.max.apply(null, cells))));   /* as wide as the widest logo cell: one logo fits the box, the next one waits outside */
      boxL = Math.round((vw - boxW) / 2);
      win.style.left = boxL + 'px';
      win.style.width = boxW + 'px';
      if (keepPhase) {
        x = phase * gw;
      } else {
        /* open with the first logo centred in the box */
        var a = track.firstElementChild.firstElementChild.getBoundingClientRect(), t0 = track.getBoundingClientRect();
        x = (a.left - t0.left) + a.width / 2 - (boxL + boxW / 2);
        x = ((x % gw) + gw) % gw;
      }
      apply();
    }

    function frame(ts) {
      if (!visible) { running = false; last = null; return; }
      if (last === null) last = ts;
      var dt = Math.min(64, ts - last);
      last = ts;
      if (!paused) {
        x += SPEED * dt / 1000;
        if (x >= gw) x -= gw;
        apply();
      }
      requestAnimationFrame(frame);
    }
    function start() { if (!running) { running = true; last = null; requestAnimationFrame(frame); } }

    function init() {
      vp.appendChild(win);
      vp.classList.add('sk-slide');
      layout(false);
      var rt = null;
      window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { layout(true); }, 120); });
      vp.addEventListener('mouseenter', function () { paused = true; });
      vp.addEventListener('mouseleave', function () { paused = false; });
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible) start();
      }).observe(vp);
    }

    /* measure only once the logo images have their real size */
    var imgs = [].slice.call(vp.querySelectorAll('img'));
    Promise.all(imgs.map(function (im) {
      return im.complete ? Promise.resolve() : new Promise(function (r) { im.addEventListener('load', r); im.addEventListener('error', r); });
    })).then(init);
  })();
  /* ---- home reviews: slider (arrows, progress bar, mouse drag, gentle autoplay until the visitor touches it) ---- */
  (function reviewSlider() {
    var root = document.querySelector('[data-sk-rev]');
    if (!root) return;
    var tr = root.querySelector('.sk-rev__track'), bar = root.querySelector('.sk-rev__bar i');
    var prev = root.querySelector('.sk-rev__prev'), next = root.querySelector('.sk-rev__next');
    function step() {
      var c = tr.querySelector('.sk-rev__card'), g = parseFloat(getComputedStyle(tr).columnGap) || 0;
      return c ? c.getBoundingClientRect().width + g : tr.clientWidth * 0.8;
    }
    function upd() {
      var max = tr.scrollWidth - tr.clientWidth, f = tr.scrollWidth ? tr.clientWidth / tr.scrollWidth : 1;
      bar.style.width = (f * 100) + '%';
      bar.style.transform = 'translateX(' + (max > 0 ? (tr.scrollLeft / max) * ((1 / f) - 1) * 100 : 0) + '%)';
      prev.disabled = tr.scrollLeft <= 2;
      next.disabled = tr.scrollLeft >= max - 2;
    }
    var stopped = false, hovered = false, visible = false, timer = null;
    function stop() { stopped = true; if (timer) { clearInterval(timer); timer = null; } }
    function go(dir) { tr.scrollBy({ left: dir * step(), behavior: 'smooth' }); }
    prev.addEventListener('click', function () { stop(); go(-1); });
    next.addEventListener('click', function () { stop(); go(1); });
    tr.addEventListener('scroll', function () { window.requestAnimationFrame(upd); }, { passive: true });
    window.addEventListener('resize', upd);
    tr.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { stop(); e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { stop(); e.preventDefault(); go(-1); }
    });
    ['touchstart', 'wheel', 'focusin'].forEach(function (ev) { tr.addEventListener(ev, stop, { passive: true }); });
    /* mouse drag */
    var drag = null, moved = false;
    tr.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      stop(); drag = { x: e.clientX, l: tr.scrollLeft }; moved = false;
    });
    window.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x;
      if (!moved && Math.abs(dx) > 5) { moved = true; tr.classList.add('is-drag'); }
      if (moved) tr.scrollLeft = drag.l - dx;
    });
    window.addEventListener('pointerup', function () {
      if (!drag) return;
      var was = moved; drag = null;
      if (was) {
        tr.classList.remove('is-drag');
        var s = step();
        tr.scrollTo({ left: Math.round(tr.scrollLeft / s) * s, behavior: 'smooth' });
        setTimeout(function () { moved = false; }, 60);
      }
    });
    tr.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); } }, true);
    /* gentle autoplay: only while visible, never after the first interaction, never with reduced motion */
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      root.addEventListener('mouseenter', function () { hovered = true; });
      root.addEventListener('mouseleave', function () { hovered = false; });
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible && !stopped && !timer) {
          timer = setInterval(function () {
            if (stopped || hovered || !visible || document.hidden) return;
            var max = tr.scrollWidth - tr.clientWidth;
            if (tr.scrollLeft >= max - 4) tr.scrollTo({ left: 0, behavior: 'smooth' }); else go(1);
          }, 4600);
        }
      }, { threshold: 0.4 }).observe(root);
    }
    upd();
  })();
  /* ---- "Made with love": the four numbers count up once when the section comes into view ---- */
  (function storyCount() {
    var nums = [].slice.call(document.querySelectorAll('.sk-story-real .vm-story__num'));
    if (!nums.length || !('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var items = [];
    nums.forEach(function (el) {
      var t = el.textContent.trim(), m = t.match(/^([\d.,]+)(.*)$/);
      if (!m) return;
      var raw = m[1].replace(/,/g, ''), n = parseFloat(raw);
      if (!(n > 1)) return; /* "1 day" stays as it is */
      var dec = (raw.split('.')[1] || '').length;
      items.push({ el: el, final: t, n: n, dec: dec, suf: m[2] });
      el.textContent = (0).toFixed(dec) + m[2];
    });
    if (!items.length) return;
    var started = false;
    function run() {
      started = true;
      var t0 = null, dur = 1500;
      function frame(ts) {
        if (t0 === null) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        items.forEach(function (it) { it.el.textContent = (it.n * e).toFixed(it.dec) + it.suf; });
        if (p < 1) requestAnimationFrame(frame);
        else items.forEach(function (it) { it.el.textContent = it.final; });
      }
      requestAnimationFrame(frame);
    }
    new IntersectionObserver(function (es, ob) {
      if (!started && es.some(function (e) { return e.isIntersecting; })) { run(); ob.disconnect(); }
    }, { threshold: 0.5 }).observe(document.querySelector('.sk-story-real .vm-story__stats'));
  })();
  /* ---- header: transparent over the hero while the page is at the top (class sk-top on <body>), solid once it scrolls ---- */
  (function headerTop() {
    function on() { document.body.classList.toggle('sk-top', (window.pageYOffset || document.documentElement.scrollTop || 0) < 12); }
    on();
    window.addEventListener('scroll', on, { passive: true });
    window.addEventListener('pageshow', on);
  })();
  /* ---- footer: link columns are accordions on phones (closed until tapped), plain open lists on wider screens; the WhatsApp tile steps aside while the big logo is on screen ---- */
  (function footerBits() {
    var accs = [].slice.call(document.querySelectorAll('.sk-ftr-acc'));
    if (accs.length) {
      var mq = window.matchMedia('(max-width: 749px)');
      var sync = function () { accs.forEach(function (d) { if (mq.matches) { if (!d.hasAttribute('data-touched')) d.open = false; } else { d.open = true; } }); };
      accs.forEach(function (d) {
        d.querySelector('summary').addEventListener('click', function (e) { if (!mq.matches) { e.preventDefault(); return; } d.setAttribute('data-touched', '1'); });
      });
      sync();
      if (mq.addEventListener) mq.addEventListener('change', sync); else mq.addListener(sync);
    }
    /* v1.3: the brand column keeps the brand and the ways to reach us. WhatsApp and email go on lines of their own, as links
       (the dot between them goes), and the address and the ISO line move down to the fine print by the copyright. The words
       stay as written; without this script the column simply looks as before */
    var brand = document.querySelector('.vm-footer__brand');
    var contact = brand && brand.querySelector('.vm-footer__contact');
    if (contact && !contact.children.length) {
      var parts = contact.textContent.replace(/\s+/g, ' ').trim().split(/ [·•|] /);
      if (parts.length > 1) {
        var waLink = document.querySelector('a[href*="wa.me/"]');
        contact.textContent = '';
        parts.forEach(function (t) {
          var m = /^(.*?)\s*(\([^)]*\))?$/.exec(t), main = m[1], digits = main.replace(/\D/g, ''), href = null;
          if (/^\S+@\S+\.\S+$/.test(main)) href = 'mailto:' + main;
          else if (/whatsapp/i.test(main) && digits.length > 9) href = waLink ? waLink.getAttribute('href') : 'https://wa.me/' + digits;
          var line = document.createElement('span');
          line.className = 'sk-ftr-line';
          var a = document.createElement(href ? 'a' : 'span');
          a.textContent = main;
          if (href) { a.href = href; if (href.indexOf('mailto:') !== 0) { a.target = '_blank'; a.rel = 'noreferrer'; } }
          line.appendChild(a);
          if (m[2]) {
            var note = document.createElement('span');
            note.className = 'sk-ftr-note';
            note.textContent = m[2];
            line.appendChild(document.createTextNode(' '));
            line.appendChild(note);
          }
          contact.appendChild(line);
        });
      }
    }
    var legalRow = document.querySelector('.vm-footer__legalrow');
    var reg = brand ? [].slice.call(brand.querySelectorAll('.vm-footer__address, .vm-footer__certification')) : [];
    if (legalRow && reg.length === 2) {
      reg.reverse().forEach(function (el) { legalRow.insertBefore(el, legalRow.firstChild); });
      legalRow.classList.add('sk-ftr-reg');
    }
    /* v1.3: the floating WhatsApp tile steps aside as soon as the footer starts (the footer lists the WhatsApp number);
       it used to wait for the giant wordmark, so it sat on the newsletter and the address while people read them */
    var ftr = document.querySelector('.vm-footer');
    if (ftr && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { document.body.classList.toggle('sk-ftr-in', es[0].isIntersecting); }, { threshold: 0 }).observe(ftr);
    }
  })();
  /* ---- v1.3: header dropdowns. The photo shows one item, which is underlined. Pointing at or tabbing to an item whose
     link carries data-sk-img swaps in its photo, caption and link; the first item comes back once the dropdown closes ---- */
  (function megaPhotos() {
    [].forEach.call(document.querySelectorAll('.vm-header__nav .sk-mega'), function (panel) {
      var tile = panel.querySelector('.sk-mega__tile');
      var img = tile && tile.querySelector('img');
      var cap = tile && tile.querySelector('span');
      var links = [].filter.call(panel.children, function (a) { return a.tagName === 'A' && a !== tile; });
      if (!img || !cap || links.length < 2) return;
      var first = links.filter(function (a) { return a.getAttribute('href') === tile.getAttribute('href'); })[0] || links[0];
      if (!first.getAttribute('data-sk-img')) first.setAttribute('data-sk-img', img.getAttribute('src'));
      var item = panel.closest('.vm-header__item'), shown = null, warmed = false, timer;
      function show(a) {
        var src = a.getAttribute('data-sk-img');
        if (a === shown || !src) return;
        if (shown) shown.classList.remove('is-shown');
        a.classList.add('is-shown');
        shown = a;
        var name = a.textContent.replace(/\s+/g, ' ').trim();
        tile.setAttribute('href', a.getAttribute('href'));
        cap.textContent = name;
        if (img.getAttribute('src') !== src) {
          img.classList.remove('sk-swap');
          void img.offsetWidth;
          img.removeAttribute('srcset');
          img.setAttribute('src', src);
          img.classList.add('sk-swap');
        }
        img.alt = name;
      }
      function warm() {
        if (warmed) return;
        warmed = true;
        links.forEach(function (a) { var s = a.getAttribute('data-sk-img'); if (s) { var pre = new Image(); pre.src = s; } });
      }
      links.forEach(function (a) {
        a.addEventListener('mouseenter', function () { show(a); });
        a.addEventListener('focus', function () { show(a); });
      });
      show(first);
      panel.setAttribute('data-sk-live', '');
      if (item) {
        item.addEventListener('mouseenter', function () { clearTimeout(timer); warm(); });
        item.addEventListener('focusin', warm);
        item.addEventListener('mouseleave', function () {
          clearTimeout(timer);
          timer = setTimeout(function () { if (!item.matches(':hover') && !item.contains(document.activeElement)) show(first); }, 300);
        });
        item.addEventListener('focusout', function () {
          setTimeout(function () { if (!item.matches(':hover') && !item.contains(document.activeElement)) show(first); }, 0);
        });
      }
    });
  })();
  /* ---- v1.3: the offer code in the announcement bar copies on tap. The text stays as written: "use " stays plain and the code
     becomes a square chip with a copy icon, which turns into a tick once the code is on the clipboard.
     v1.4: the same chip for the code inside the product page's PREPAID5 line; the words around it stay as they are ---- */
  function offerCode(st, liveBox) {
    if (!st || st.children.length) return;
    var m = /^([\s\S]*?)\b([A-Z0-9]{4,20})\b([\s\S]*)$/.exec(st.textContent);
    if (!m || !/[A-Z]/.test(m[2])) return;
    var code = m[2], timer;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sk-code';
    btn.setAttribute('aria-label', 'Copy code ' + code);
    var txt = document.createElement('span');
    txt.textContent = code;
    btn.appendChild(txt);
    btn.insertAdjacentHTML('beforeend',
      '<svg class="sk-code__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true" focusable="false"><rect x="8" y="8" width="13" height="13"/><path d="M16 8V3H3v13h5"/></svg>' +
      '<svg class="sk-code__done" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true" focusable="false"><path d="M20 6 9 17l-5-5"/></svg>');
    var live = document.createElement('span');
    live.className = 'sk-sr';
    live.setAttribute('aria-live', 'polite');
    st.textContent = m[1];
    st.appendChild(btn);
    if (m[3]) st.appendChild(document.createTextNode(m[3]));
    liveBox.appendChild(live);
    function done() {
      btn.classList.add('is-copied');
      live.textContent = 'Copied ' + code;
      clearTimeout(timer);
      timer = setTimeout(function () { btn.classList.remove('is-copied'); live.textContent = ''; }, 1800);
    }
    function pick() { var r = document.createRange(), s = window.getSelection(); r.selectNodeContents(txt); s.removeAllRanges(); s.addRange(r); }
    btn.addEventListener('click', function () {
      if (navigator.clipboard && window.isSecureContext) { navigator.clipboard.writeText(code).then(done, pick); return; }
      pick();
      try { if (document.execCommand('copy')) done(); } catch (e) {}
    });
  }
  var codeBar = document.querySelector('.vm-announcement');
  offerCode(codeBar && codeBar.querySelector('strong'), codeBar);
  var codeLine = document.querySelector('.vm-buy__prepaid');
  offerCode(codeLine && codeLine.querySelector('span'), codeLine);
})();
