() => {
  const s = document.querySelector('section.vm-logostrip--plain'); if (!s) return 'no strip';
  const logos = [...s.querySelector('.vm-logostrip__group').querySelectorAll('.vm-logostrip__logo img')];
  const rows = {};
  for (const i of logos) { const r = i.getBoundingClientRect(); const k = Math.round((r.top + r.height / 2) / 6); (rows[k] = rows[k] || []).push(r); }
  const centre = innerWidth / 2 - (innerWidth - document.documentElement.clientWidth) / 2;
  const dev = Object.values(rows).map(rs => { const l = Math.min(...rs.map(r => r.left)), rr = Math.max(...rs.map(r => r.right)); return Math.round((l + rr) / 2 - document.documentElement.clientWidth / 2); });
  return JSON.stringify({ n: logos.length, rows: Object.keys(rows).length, dev, ovf: document.documentElement.scrollWidth - document.documentElement.clientWidth });
}
