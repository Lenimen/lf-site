// Contrôle joué dans la page, par controle/ecran.py, dans le moteur de Safari et dans Chrome : il fait défiler la page comme un pouce
// et regarde, à chaque arrêt, ce qui est réellement peint au-dessus de chaque ligne de texte et de chaque bouton.
// Résultat : window.__lf (JSON). Né le 26/12/2026 : un titre passait derrière une photo dans Safari, pas dans Chrome.
(() => {
  window.__lf = null;
  const VH = innerHeight, VW = innerWidth;
  const racine = document.querySelector('.pg:not([hidden])') || document.body; // aperçu : la page affichée
  // Deuxième passage : tous les blocs repliés ouverts et, dans chaque groupe d'onglets, le dernier choix au lieu du premier
  if (window.__lfEtat === 'deplie') {
    racine.querySelectorAll('details').forEach(d => { d.open = true; });
    const groupes = new Map();
    racine.querySelectorAll('input[type=radio]').forEach(r => { if (!r.disabled) groupes.set(r.name || r, r); });
    groupes.forEach(r => { if (!r.checked) r.click(); });
  }
  const force = document.createElement('style');
  force.textContent = '*{pointer-events:auto!important}'; // sinon un calque « intouchable » n'apparaît pas dans la pile
  document.head.append(force);
  const deuxImages = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const nom = e => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') +
    (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/).join('.') : '');
  const alpha = c => {
    if (!c || c === 'transparent') return 0;
    let m = /^rgba?\(([^)]+)\)/.exec(c);
    if (m) { const p = m[1].split(/[,\s/]+/).filter(Boolean); return p.length > 3 ? parseFloat(p[3]) : 1; }
    m = /\/\s*([\d.]+%?)\s*\)/.exec(c);
    return m ? (m[1].endsWith('%') ? parseFloat(m[1]) / 100 : parseFloat(m[1])) : 1;
  };
  let cacheInv = new Map();
  const invisible = e => {
    if (!e || e.nodeType !== 1) return false;
    if (cacheInv.has(e)) return cacheInv.get(e);
    const s = getComputedStyle(e);
    let v = s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) < 0.05 ||
      /inset\(50%\)/.test(s.clipPath) ||                                   // texte réservé aux lecteurs d'écran (.cache)
      (e.checkVisibility && !e.checkVisibility());                           // contenu d'un bloc replié
    if (!v && e.parentElement && e.parentElement.tagName === 'DETAILS' && !e.parentElement.open && e.tagName !== 'SUMMARY') v = true;
    if (!v) { const r = e.getBoundingClientRect(); if (r.right < 0 || r.left > VW + 2000) v = true; }  // rangé hors de l'écran exprès (lien « Aller au contenu »)
    v = v || invisible(e.parentElement);
    cacheInv.set(e, v);
    return v;
  };
  // Cet élément peint-il quelque chose à cet endroit ? (fond, image, ou un autre texte)
  const peint = (e, x, y) => {
    if (invisible(e)) return false;
    if (/^(IMG|VIDEO|CANVAS|IFRAME|INPUT|SELECT|TEXTAREA)$/.test(e.tagName) || e.tagName.toLowerCase() === 'svg' || e.ownerSVGElement) return true;
    const s = getComputedStyle(e);
    if (alpha(s.backgroundColor) > 0.05 || s.backgroundImage !== 'none') return true;
    for (const ps of ['::before', '::after']) {
      const p = getComputedStyle(e, ps);
      if (p.content && p.content !== 'none' && p.content !== 'normal' && p.position !== 'static' &&
          (alpha(p.backgroundColor) > 0.05 || p.backgroundImage !== 'none')) return true;
    }
    for (const n of e.childNodes) {
      if (n.nodeType !== 3 || !n.nodeValue.trim()) continue;
      const r = document.createRange();
      r.selectNodeContents(n);
      for (const q of r.getClientRects()) if (x >= q.left && x <= q.right && y >= q.top && y <= q.bottom) return true;
    }
    return false;
  };
  // Le point est-il hors de la fenêtre d'un bloc qui défile ou qui rogne ? « glisse » = on y arrive en glissant, « rogne » = coupé net
  const fenetre = (p, x, y) => {
    for (let a = p; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
      const s = getComputedStyle(a);
      const ox = s.overflowX, oy = s.overflowY;
      if (ox === 'visible' && oy === 'visible') continue;
      const r = a.getBoundingClientRect();
      const horsX = x < r.left - 1 || x > r.right + 1, horsY = y < r.top - 1 || y > r.bottom + 1;
      if (horsX && ox !== 'visible') return /auto|scroll/.test(ox) ? 'glisse' : 'rogne ' + nom(a);
      if (horsY && oy !== 'visible') return /auto|scroll/.test(oy) ? 'glisse' : 'rogne ' + nom(a);
    }
    return '';
  };
  // Sous un élément fixe (la bulle du menu), le texte se dégage en faisant défiler : défaut seulement en bout de page
  const fixe = e => { for (let a = e; a && a.nodeType === 1; a = a.parentElement) if (getComputedStyle(a).position === 'fixed') return true; return false; };
  const glisseX = e => { for (let a = e; a && a !== document.body; a = a.parentElement) if (/auto|scroll/.test(getComputedStyle(a).overflowX)) return true; return false; };

  const textes = [];
  const tw = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) {
    const p = n.parentElement;
    if (p && n.nodeValue.trim() && !/^(SCRIPT|STYLE|NOSCRIPT|OPTION|TITLE|TEMPLATE)$/.test(p.tagName)) textes.push(n);
  }
  const boutons = [...racine.querySelectorAll('a[href],button,summary,label,select,textarea,input:not([type=hidden])')];
  const photos = [...racine.querySelectorAll('img')];
  const releve = new Map(); // nœud de texte → {tot, couv, par, y}
  const defBoutons = new Map(), defPhotos = new Map(), hors = new Map();
  let nPoints = 0, nBoutons = 0;

  const passe = (yy, haut, bas, fin) => {
    const degage = (e, y) => fixe(e) && !(yy === 0 && y < VH / 2) && !(fin && y > VH / 2);
    cacheInv = new Map();
    force.disabled = false;
    for (const n of textes) {
      const p = n.parentElement;
      const pr = p.getBoundingClientRect();
      if (pr.bottom < haut - 200 || pr.top > bas + 200 || invisible(p)) continue;
      const r = document.createRange();
      r.selectNodeContents(n);
      for (const q of r.getClientRects()) {
        if (q.width < 4 || q.height < 4 || q.bottom < haut || q.top > bas) continue;
        if (((q.right > VW + 2 && q.left < VW) || (q.left < -2 && q.right > 0)) && !glisseX(p) && fenetre(p, Math.min(Math.max(q.left, 1), VW - 1), q.top + q.height / 2) !== 'glisse')
          hors.set(n, {texte: n.nodeValue.trim().slice(0, 50), dans: nom(p), y: Math.round(yy + q.top), bord: Math.round(q.left < -2 ? q.left : q.right)});
        for (const fy of [0.25, 0.5, 0.75]) {
          const y = q.top + q.height * fy;
          if (y < haut || y > bas) continue;
          for (const fx of [0.1, 0.5, 0.9]) {
            const x = q.left + q.width * fx;
            if (x < 1 || x > VW - 1) continue;
            const f = fenetre(p, x, y);
            if (f === 'glisse') continue;
            nPoints++;
            let v = f || null;
            if (!v) {
              for (const e of document.elementsFromPoint(x, y)) {
                if (e === p || p.contains(e)) { v = 'ok'; break; }
                if (e.contains(p) && /auto|scroll/.test(getComputedStyle(e).overflowX + getComputedStyle(e).overflowY)) { v = 'ok'; break; } // la barre de défilement de son propre cadre
                if (peint(e, x, y)) { v = degage(e, y) ? 'ok' : nom(e); break; }
              }
            }
            const d = releve.get(n) || {tot: 0, couv: 0, par: '', y: 0};
            d.tot++;
            if (v !== 'ok') { d.couv++; if (!d.par) { d.par = v || 'absent'; d.y = Math.round(yy + y); } }
            releve.set(n, d);
          }
        }
      }
    }
    force.disabled = true; // les boutons se testent avec le vrai réglage : un calque intouchable ne gêne pas le doigt
    for (const b of boutons) {
      const lignes = b.getClientRects();
      const r = lignes.length > 1 ? lignes[0] : b.getBoundingClientRect();
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      if (r.width < 8 || r.height < 8 || cy < haut || cy > bas || cx < 1 || cx > VW - 1 || invisible(b)) continue;
      if (fenetre(b.parentElement || b, cx, cy) === 'glisse') continue;
      const t = document.elementFromPoint(cx, cy);
      if (!t) continue;
      nBoutons++;
      const lie = (u, w) => u.labels && [...u.labels].some(l => l === w || l.contains(w) || w.contains(l));
      const ok = t === b || b.contains(t) || (t.contains(b) && /^(A|LABEL|SUMMARY|BUTTON)$/.test(t.tagName)) || lie(b, t) || lie(t, b) ||
        (b.tagName === 'LABEL' && b.control === t);
      if (!ok && !degage(t, cy) && !defBoutons.has(b))
        defBoutons.set(b, {texte: (b.innerText || b.getAttribute('aria-label') || b.value || '').trim().slice(0, 50), bouton: nom(b), par: nom(t), y: Math.round(yy + cy)});
    }
    // Une photo en pied affichée toute petite = bloc écrasé (l'estrade du posing, 26/12/2026 : 90 px sur un écran de 841).
    // Seuil : 15 % de la hauteur de l'écran, 90 px au moins. Sur le plus petit écran, la photo du premier écran descend exprès vers 96 px.
    for (const im of photos) {
      if (!im.complete || !im.naturalWidth || im.naturalHeight < im.naturalWidth * 1.15 || im.naturalHeight < 500 || invisible(im)) continue;
      const r = im.getBoundingClientRect();
      if (r.bottom < haut || r.top > bas || r.width < 2) continue;
      if (r.height < Math.max(90, VH * 0.15) && !im.closest('[data-petit]') && !defPhotos.has(im))
        defPhotos.set(im, {photo: (im.getAttribute('src') || '').split('/').pop(), dans: nom(im.parentElement), hauteur: Math.round(r.height), y: Math.round(yy + r.top)});
    }
  };

  (async () => {
    try {
      const pas = Math.round(VH / 4);
      for (let y = 0, tours = 0; tours < 400; y += pas, tours++) {
        const max = Math.max(0, document.documentElement.scrollHeight - VH), yy = Math.min(y, max);
        scrollTo({top: yy, behavior: 'instant'});
        await deuxImages();
        passe(yy, yy === 0 ? 0 : VH * 0.15, yy >= max ? VH : VH * 0.85, yy >= max);
        if (yy >= max) break;
      }
      force.remove();
      const couverts = [];
      for (const [n, d] of releve) {
        if (d.couv < 2 && d.couv / d.tot < 0.25) continue; // un point isolé = bord d'arrondi, pas un texte caché
        couverts.push({texte: n.nodeValue.trim().slice(0, 50), dans: nom(n.parentElement), par: d.par, points: d.couv + '/' + d.tot, y: d.y});
      }
      const d = document.documentElement, debords = [];
      if (d.scrollWidth > VW + 1)
        for (const e of racine.querySelectorAll('*')) {
          const r = e.getBoundingClientRect();
          if (r.width && r.right > VW + 1 && !glisseX(e) && debords.length < 6) debords.push(nom(e) + ' jusqu\'à ' + Math.round(r.right));
        }
      // Une photo étirée : sa boîte n'a pas les proportions du fichier et rien ne la recadre (object-fit resté à « fill »).
      // Née le 26/12/2026 : les photos de dos d'un élève, 720×854 dans une boîte 3:4, vues par Leni dans un onglet que ce contrôle n'ouvrait pas.
      // Une photo cachée (autre onglet, bloc replié) n'a pas de boîte : elle est jugée sur ses règles, aspect-ratio ou largeur et hauteur fixées.
      const etirees = [];
      const vraieTaille = async im => {
        if (im.complete && im.naturalWidth) return [im.naturalWidth, im.naturalHeight];
        const src = im.currentSrc || im.src;
        if (!src) return null;
        const t = new Image();
        t.src = src;
        try { await t.decode(); } catch (e) { return null; }
        return t.naturalWidth ? [t.naturalWidth, t.naturalHeight] : null;
      };
      for (const im of photos) {
        const s = getComputedStyle(im), src = im.currentSrc || im.src || '';
        if (s.objectFit !== 'fill' || /\.svg(\?|$)|^data:image\/svg/.test(src)) continue; // un SVG garde seul ses proportions
        const n = await vraieTaille(im);
        if (!n || Math.min(n[0], n[1]) < 100) continue;
        const vrai = n[0] / n[1], r = im.getBoundingClientRect(), px = v => parseFloat(v) || 0;
        let boite = 0, ou = '';
        if (r.width >= 40 && r.height >= 40 && !invisible(im)) {
          boite = (r.width - px(s.paddingLeft) - px(s.paddingRight) - px(s.borderLeftWidth) - px(s.borderRightWidth)) /
                  (r.height - px(s.paddingTop) - px(s.paddingBottom) - px(s.borderTopWidth) - px(s.borderBottomWidth));
          ou = 'affichée';
        } else {
          const m = /^([\d.]+)\s*\/\s*([\d.]+)$/.exec(s.aspectRatio || '');
          if (/px$/.test(s.width) && /px$/.test(s.height) && px(s.height)) boite = px(s.width) / px(s.height);
          else if (m && parseFloat(m[2])) boite = parseFloat(m[1]) / parseFloat(m[2]);
          ou = 'cachée (autre onglet ou bloc replié)';
        }
        if (boite && Math.abs(boite / vrai - 1) > 0.03)
          etirees.push({photo: (im.getAttribute('data-i') || im.getAttribute('src') || '').split('/').pop().slice(0, 60), dans: nom(im.parentElement),
            fichier: n[0] + 'x' + n[1], vrai: vrai.toFixed(3), boite: boite.toFixed(3), ou});
      }
      scrollTo({top: 0, behavior: 'instant'});
      window.__lf = JSON.stringify({hauteur: d.scrollHeight, largeur: d.scrollWidth, ecran: VW + 'x' + VH, textes: releve.size, points: nPoints, boutons: nBoutons,
        couverts, boutonsCaches: [...defBoutons.values()], photos: [...defPhotos.values()], etirees, hors: [...hors.values()], debords});
    } catch (e) {
      window.__lf = JSON.stringify({erreur: String(e && e.stack || e)});
    }
  })();
})();
