/* Product page behaviour (design preview): draggable gallery, quiet sticky bar. Loaded on /products/* only. */
(function () {
  'use strict';
  var pdp = document.querySelector('.vm-pdp');
  if (!pdp) return;

  /* ---------- 1. gallery: slides with the mouse too (touch and trackpad already scroll), counter, no accidental zoom after a drag ---------- */
  var gallery = pdp.querySelector('[data-vm-gallery]');
  var track = gallery && gallery.querySelector('[data-vm-gallery-track]');
  if (track) {
    var slides = [].slice.call(track.querySelectorAll('[data-vm-slide]'));
    var stage = track.closest('.vm-gallery__stage') || track.parentNode;
    var cnt = document.createElement('span');
    cnt.className = 'sk-gcount';
    cnt.setAttribute('aria-hidden', 'true');
    stage.insertBefore(cnt, stage.firstChild);      /* first child so it can stick to the top while the photos scroll on desktop */
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var stacked = function () { return window.innerWidth >= 990 && track.scrollWidth <= track.clientWidth + 2; };   /* desktop: the photos are stacked and the page scrolls through them */
    var idx = function () {
      if (stacked()) {
        var mid = window.innerHeight * 0.45, best = 0;
        slides.forEach(function (sl, k) { if (sl.getBoundingClientRect().top <= mid) best = k; });
        return best;
      }
      return Math.max(0, Math.min(slides.length - 1, Math.round(track.scrollLeft / Math.max(1, track.clientWidth))));
    };
    var paint = function () { cnt.innerHTML = '<b>' + pad(idx() + 1) + '</b> / ' + pad(slides.length); };
    paint();
    track.addEventListener('scroll', function () { window.requestAnimationFrame(paint); }, { passive: true });
    window.addEventListener('resize', paint);
    var tick = false;
    window.addEventListener('scroll', function () { if (!tick) { tick = true; window.requestAnimationFrame(function () { tick = false; paint(); }); } }, { passive: true });
    [].forEach.call(track.querySelectorAll('img'), function (im) { im.setAttribute('draggable', 'false'); });
    /* the enlarged view uses the photo that is on the page (the live CDN path in data-vm-zoom-src does not exist in the preview) */
    slides.forEach(function (sl) { var im = sl.querySelector('img'); if (im && sl.hasAttribute('data-vm-zoom-src')) sl.setAttribute('data-vm-zoom-src', im.currentSrc || im.src); });

    var drag = null, moved = false;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0 || stacked()) return;
      drag = { x: e.clientX, l: track.scrollLeft }; moved = false;
    });
    window.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dx = e.clientX - drag.x;
      if (!moved && Math.abs(dx) > 5) { moved = true; track.classList.add('is-drag'); }
      if (moved) track.scrollLeft = drag.l - dx;
    });
    window.addEventListener('pointerup', function () {
      if (!drag) return;
      var was = moved, start = drag.l; drag = null;
      if (!was) return;
      var w = track.clientWidth, to = Math.round(track.scrollLeft / w);
      if (Math.abs(track.scrollLeft - start) > w * 0.12) to = track.scrollLeft > start ? Math.ceil(start / w + 0.01) : Math.floor(start / w - 0.01);
      to = Math.max(0, Math.min(slides.length - 1, to));
      track.scrollTo({ left: to * w, behavior: 'smooth' });      /* snapping stays off (is-drag) until this glide has finished */
      setTimeout(function () { track.classList.remove('is-drag'); moved = false; }, 520);
    });
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); } }, true);
    track.setAttribute('tabindex', '0');
    track.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      e.preventDefault();
      track.scrollTo({ left: (idx() + (e.key === 'ArrowRight' ? 1 : -1)) * track.clientWidth, behavior: 'smooth' });
    });
  }

  /* ---------- 2. the buy buttons: sticky bar appears only once they have scrolled away, and steps aside near the footer ---------- */
  var bar = document.querySelector('.vm-sticky-atc');
  var anchor = pdp.querySelector('.vm-buy .vm-buynow') || pdp.querySelector('.vm-buy [data-vm-atc-btn]');
  if (bar && anchor && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      var e = es[0];
      var on = !e.isIntersecting && (e.boundingClientRect.top < 0 || (window.innerWidth >= 990 && window.scrollY > 300));   /* desktop: the buy box scrolls inside itself, so also when the buttons are pushed below its visible part */
      bar.classList.toggle('sk-in', on);
      document.body.classList.toggle('sk-sticky-on', on);
    }, { threshold: 0 }).observe(anchor);
  }

  /* ---------- 2b. tabs instead of accordions (Skims layout): the accordion titles become tabs, the bodies become panels ---------- */
  var acc = pdp.querySelector('.vm-accordion');
  if (acc && !acc.classList.contains('sk-tabs-on')) {
    var items = [].slice.call(acc.children).filter(function (d) { return d.tagName === 'DETAILS' && d.querySelector('summary') && d.querySelector('.vm-accordion__body'); });
    if (items.length > 1) {
      var box = document.createElement('div'); box.className = 'sk-tabs';
      var list = document.createElement('div'); list.className = 'sk-tabs__list'; list.setAttribute('role', 'tablist');
      var tabs = [], panels = [], start = 0;
      items.forEach(function (d, i) {
        var tab = document.createElement('button'), panel = d.querySelector('.vm-accordion__body');
        tab.type = 'button'; tab.className = 'sk-tabs__tab'; tab.setAttribute('role', 'tab');
        tab.textContent = d.querySelector('summary').textContent.replace(/\s+/g, ' ').trim();
        tab.id = 'sk-tab-' + i; panel.id = panel.id || 'sk-panel-' + i;
        tab.setAttribute('aria-controls', panel.id); panel.setAttribute('role', 'tabpanel'); panel.setAttribute('aria-labelledby', tab.id);
        panel.classList.add('sk-tabs__panel');
        if (d.hasAttribute('open')) start = i;
        list.appendChild(tab); tabs.push(tab); panels.push(panel);
      });
      var pick = function (n, focus) {
        tabs.forEach(function (t, i) { var on = i === n; t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1; panels[i].hidden = !on; });
        if (focus) tabs[n].focus();
      };
      list.addEventListener('click', function (e) { var t = e.target.closest('.sk-tabs__tab'); if (t) pick(tabs.indexOf(t)); });
      list.addEventListener('keydown', function (e) {
        var cur = tabs.indexOf(document.activeElement); if (cur < 0) return;
        if (e.key === 'ArrowRight') { e.preventDefault(); pick((cur + 1) % tabs.length, true); }
        if (e.key === 'ArrowLeft') { e.preventDefault(); pick((cur + tabs.length - 1) % tabs.length, true); }
      });
      box.appendChild(list); panels.forEach(function (p) { box.appendChild(p); });
      acc.insertBefore(box, acc.firstChild); acc.classList.add('sk-tabs-on'); pick(start);
    }
  }

  /* ---------- 3. "Features of" video section: arrives once when it scrolls into view (without JS everything simply shows) ---------- */
  var pv = document.querySelector('.vm-pvideo');
  if (pv && 'IntersectionObserver' in window) {
    pv.classList.add('sk-pv-js');
    new IntersectionObserver(function (es, o) {
      if (es[0].isIntersecting) { pv.classList.add('sk-pv-in'); o.disconnect(); }
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' }).observe(pv);
  }

  /* ---------- 4. the WhatsApp tile steps aside while the page scrolls down (it covered the text being read) and comes back on any scroll up ---------- */
  if (document.querySelector('.vm-wa-float')) {
    var waY = window.pageYOffset || 0, waTick = false;
    window.addEventListener('scroll', function () {
      if (waTick) return; waTick = true;
      window.requestAnimationFrame(function () {
        waTick = false;
        var y = window.pageYOffset || 0, d = y - waY;
        if (Math.abs(d) < 6) return;
        document.body.classList.toggle('sk-wa-away', d > 0 && y > 240);
        waY = y;
      });
    }, { passive: true });
  }
})();
