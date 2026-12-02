/* Layout editor for the design preview: drag the sections in a panel (or use the arrows) and the page reorders live.
   The order is saved on the local preview server (_build/section_order.json) and baked into the page by build.py.
   Switch it off for a real hand-off with LAYOUT_EDITOR = False in _build/build.py. */
(function () {
  'use strict';
  var main = document.getElementById('MainContent') || document.querySelector('main');
  if (!main || !main.getAttribute('data-sk-default')) return;
  var page = location.pathname.replace(/\/+$/, '') || '/';
  var DEFAULT = main.getAttribute('data-sk-default').split(',').filter(Boolean);

  var LABELS = {
    hero: 'Hero', new_arrivals: 'New arrivals', retailers: 'Marketplace band', signature: 'Built for skin',
    collections: 'What are you dressing for?', trust: 'Trust strip', steps: 'How to wear it right',
    band: 'Dress with purpose', reviews: 'Reviews', story: 'Made with love'
  };

  function key(el) { return (el.id || '').replace(/^shopify-section-/, ''); }
  function secs() {
    return [].slice.call(main.children).filter(function (c) { return c.classList && c.classList.contains('shopify-section') && c.id; });
  }
  function order() { return secs().map(key); }
  function label(el) {
    var k = key(el).split('__').pop();
    if (LABELS[k]) return LABELS[k];
    var h = el.querySelector('h1,h2,h3');
    if (h && h.textContent.trim()) return h.textContent.trim().slice(0, 40);
    return k.replace(/[_-]+/g, ' ').replace(/^\w/, function (c) { return c.toUpperCase(); });
  }
  function apply(ids) {
    var cur = secs(), by = {}, next = [];
    cur.forEach(function (e) { by[key(e)] = e; });
    ids.forEach(function (i) { if (by[i] && next.indexOf(by[i]) < 0) next.push(by[i]); });
    cur.forEach(function (e) { if (next.indexOf(e) < 0) next.push(e); });
    var ref = cur[cur.length - 1].nextSibling;
    next.forEach(function (e) { main.insertBefore(e, ref); });
  }
  if (secs().length < 2) return;

  /* an order that could not be saved on the server earlier is kept in this browser */
  try {
    var loc = JSON.parse(localStorage.getItem('skLayout:' + page) || 'null');
    if (loc && loc.join() !== order().join()) apply(loc);
  } catch (e) { /* ignore */ }

  /* ---------- UI ---------- */
  function mk(tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; }
  var ICON_UP = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 15 6-6 6 6"/></svg>';
  var ICON_DOWN = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
  var toggle = mk('button', 'sk-lay-toggle', '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 4v16M8 4 4 8M8 4l4 4M16 20V4m0 16-4-4m4 4 4-4"/></svg><span>Edit layout</span>');
  toggle.type = 'button';
  var panel = mk('aside', 'sk-lay-panel',
    '<div class="sk-lay-head"><strong>Sections</strong><span>Drag a row to move that section</span></div>' +
    '<ol class="sk-lay-list"></ol>' +
    '<div class="sk-lay-foot"><span class="sk-lay-status" role="status"></span>' +
    '<button type="button" data-act="reset">Reset order</button><button type="button" data-act="done" class="is-primary">Done</button></div>');
  panel.setAttribute('aria-label', 'Section order');
  var list = panel.querySelector('.sk-lay-list');
  var statusEl = panel.querySelector('.sk-lay-status');
  document.body.appendChild(toggle);
  document.body.appendChild(panel);

  function status(t) { statusEl.textContent = t || ''; }

  function dotColour(sec) {
    var w = sec.getBoundingClientRect().width || 1, nodes = sec.querySelectorAll('*'), n = Math.min(nodes.length, 60);
    for (var i = 0; i < n; i++) {
      var c = getComputedStyle(nodes[i]).backgroundColor;
      if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent' && nodes[i].getBoundingClientRect().width >= w * 0.4) return c;
    }
    return '#faf8f4';
  }

  function render() {
    list.innerHTML = '';
    secs().forEach(function (sec, idx, arr) {
      var li = mk('li', 'sk-lay-row');
      li.draggable = true;
      li.setAttribute('data-id', key(sec));
      li.innerHTML = '<span class="sk-lay-grip" aria-hidden="true">⋮⋮</span><i class="sk-lay-dot"></i>' +
        '<button type="button" class="sk-lay-name"></button>' +
        '<span class="sk-lay-mv"><button type="button" data-mv="-1" aria-label="Move up">' + ICON_UP + '</button><button type="button" data-mv="1" aria-label="Move down">' + ICON_DOWN + '</button></span>';
      li.querySelector('.sk-lay-name').textContent = label(sec);
      li.querySelector('.sk-lay-dot').style.background = dotColour(sec);
      li.querySelector('[data-mv="-1"]').disabled = idx === 0;
      li.querySelector('[data-mv="1"]').disabled = idx === arr.length - 1;
      list.appendChild(li);
    });
    chips();
  }

  /* little move buttons on the page itself while editing */
  function chips() {
    [].slice.call(document.querySelectorAll('.sk-lay-chip')).forEach(function (c) { c.remove(); });
    if (!document.body.classList.contains('sk-lay-on')) return;
    secs().forEach(function (sec, idx, arr) {
      var c = mk('div', 'sk-lay-chip');
      c.innerHTML = '<span></span><button type="button" data-mv="-1" aria-label="Move this section up">' + ICON_UP + '</button><button type="button" data-mv="1" aria-label="Move this section down">' + ICON_DOWN + '</button>';
      c.querySelector('span').textContent = label(sec);
      c.querySelector('[data-mv="-1"]').disabled = idx === 0;
      c.querySelector('[data-mv="1"]').disabled = idx === arr.length - 1;
      c.setAttribute('data-id', key(sec));
      sec.appendChild(c);
    });
  }

  var timer = null;
  function save(ids) {
    var same = ids.join() === DEFAULT.join();
    clearTimeout(timer);
    status('Saving…');
    timer = setTimeout(function () {
      fetch('/__layout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ page: page, order: same ? null : ids }) })
        .then(function (r) { if (!r.ok) throw new Error('save'); return r.json(); })
        .then(function () { try { localStorage.removeItem('skLayout:' + page); } catch (e) { /* ignore */ } status('Saved ✓ stays after refresh'); })
        .catch(function () {
          try { if (same) localStorage.removeItem('skLayout:' + page); else localStorage.setItem('skLayout:' + page, JSON.stringify(ids)); } catch (e) { /* ignore */ }
          status('Saved in this browser only');
        });
    }, 450);
  }

  function show(id) {
    var sec = document.getElementById('shopify-section-' + id);
    if (!sec) return;
    sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
    sec.classList.add('sk-lay-pulse');
    setTimeout(function () { sec.classList.remove('sk-lay-pulse'); }, 1200);
  }

  function commit(ids, moved) {
    apply(ids);
    render();
    save(ids);
    if (moved) show(moved);
  }

  function move(id, dir) {
    var ids = order(), i = ids.indexOf(id), j = i + dir;
    if (i < 0 || j < 0 || j >= ids.length) return;
    ids.splice(j, 0, ids.splice(i, 1)[0]);
    commit(ids, id);
  }

  /* ---------- events ---------- */
  function setOpen(on) {
    document.body.classList.toggle('sk-lay-on', on);
    panel.classList.toggle('is-open', on);
    toggle.querySelector('span').textContent = on ? 'Close editor' : 'Edit layout';
    if (on) { status(''); render(); } else { chips(); }
  }
  toggle.addEventListener('click', function () { setOpen(!panel.classList.contains('is-open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel.classList.contains('is-open')) setOpen(false); });

  panel.addEventListener('click', function (e) {
    var mv = e.target.closest('[data-mv]');
    if (mv) { move(mv.closest('li').getAttribute('data-id'), +mv.getAttribute('data-mv')); return; }
    var nm = e.target.closest('.sk-lay-name');
    if (nm) { show(nm.closest('li').getAttribute('data-id')); return; }
    var act = e.target.closest('[data-act]');
    if (!act) return;
    if (act.getAttribute('data-act') === 'done') setOpen(false);
    if (act.getAttribute('data-act') === 'reset') commit(DEFAULT.slice(), null);
  });
  document.addEventListener('click', function (e) {
    var mv = e.target.closest('.sk-lay-chip [data-mv]');
    if (mv) move(mv.closest('.sk-lay-chip').getAttribute('data-id'), +mv.getAttribute('data-mv'));
  });

  /* drag and drop of the rows: the row follows the pointer, the page reorders when it is dropped */
  var drag = null;
  list.addEventListener('dragstart', function (e) {
    var li = e.target.closest && e.target.closest('li');
    if (!li) return;
    drag = li;
    li.classList.add('is-drag');
    e.dataTransfer.effectAllowed = 'move';
    try { e.dataTransfer.setData('text/plain', li.getAttribute('data-id')); } catch (x) { /* ignore */ }
  });
  list.addEventListener('dragover', function (e) {
    if (!drag) return;
    e.preventDefault();
    e.dataTransfer.dropEffect = 'move';
    var li = e.target.closest('li');
    if (!li || li === drag) return;
    var r = li.getBoundingClientRect();
    list.insertBefore(drag, e.clientY > r.top + r.height / 2 ? li.nextSibling : li);
  });
  list.addEventListener('drop', function (e) { if (drag) e.preventDefault(); });
  list.addEventListener('dragend', function () {
    if (!drag) return;
    var li = drag; drag = null;
    li.classList.remove('is-drag');
    var ids = [].slice.call(list.children).map(function (r) { return r.getAttribute('data-id'); });
    if (ids.join() !== order().join()) commit(ids, li.getAttribute('data-id'));
    else render();
  });
  list.addEventListener('mouseover', function (e) {
    var li = e.target.closest('li');
    secs().forEach(function (s) { s.classList.toggle('sk-lay-hl', !!li && key(s) === li.getAttribute('data-id')); });
  });
  list.addEventListener('mouseleave', function () { secs().forEach(function (s) { s.classList.remove('sk-lay-hl'); }); });
})();
