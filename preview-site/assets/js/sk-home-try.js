/* Velomora home: trials for the founder (v1.3). Loaded in <head> on the home page only, before the page draws.
   Marks which trials are on as classes on <html>; ?try=off shows none, ?try=hero,tiles shows only those.
   T4 (short product names) is the one trial that needs script: each card name is cut at its first " | " or " - "
   and loses " for Women", so no new words are written. In the live theme this would be a short-name metafield. */
(function () {
  var ALL = ['hero', 'header', 'tiles', 'names', 'news'];
  var m = location.search.match(/[?&]try=([^&#]*)/);
  var on = m ? decodeURIComponent(m[1]).split(',') : ALL;
  var html = document.documentElement;
  ALL.forEach(function (k) { if (on.indexOf(k) > -1) html.classList.add('try-' + k); });

  function shortNames() {
    if (!html.classList.contains('try-names')) return;
    var names = document.querySelectorAll('main[data-template="index"] .vm-pcard__name');
    for (var i = 0; i < names.length; i++) {
      var el = names[i];
      var full = el.textContent.replace(/\s+/g, ' ').trim();
      var short = full.split(/\s+[|–-]\s+/)[0].replace(/\s+for women\b/i, '').trim();
      if (short && short !== full) { el.textContent = short; el.setAttribute('data-full-title', full); }
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', shortNames);
  else shortNames();
})();
