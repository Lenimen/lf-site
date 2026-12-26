// Relevé de la place de chaque bloc de la page : le même code tourne dans Chrome et dans Safari, puis ecran.py compare.
(() => {
  const out = [], vus = {};
  const saute = ['script', 'style', 'br', 'option', 'source', 'path', 'circle', 'line', 'rect', 'g', 'polyline', 'polygon', 'defs', 'use', 'symbol'];
  const racine = document.querySelector('.pg:not([hidden])') || document.body;
  const marche = (el, chemin) => {
    const tag = el.tagName.toLowerCase();
    if (saute.includes(tag)) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none') return;
    const r = el.getBoundingClientRect();
    const cls = (typeof el.className === 'string' && el.className.trim()) ? '.' + el.className.trim().split(/\s+/).join('.') : '';
    const base = chemin + '>' + tag + cls;
    vus[base] = (vus[base] || 0) + 1;
    const cle = base + '[' + vus[base] + ']';
    if (r.width > 0 || r.height > 0) out.push([cle, Math.round(r.left), Math.round(r.top + scrollY), Math.round(r.width), Math.round(r.height), cs.display === 'inline' ? 1 : 0]);
    for (const c of el.children) marche(c, cle);
  };
  marche(racine, '');
  const d = document.documentElement;
  return JSON.stringify({w: innerWidth, h: innerHeight, sh: d.scrollHeight, sw: d.scrollWidth, els: out});
})()
