// Confort seulement : sans ce fichier, tout le texte et les dates restent lisibles.
{
  const mois = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  const jour = 864e5;
  const n0 = new Date(), auj = Date.UTC(n0.getFullYear(), n0.getMonth(), n0.getDate());
  const fr = t => { const d = new Date(t); return `${d.getUTCDate()} ${mois[d.getUTCMonth()]} ${d.getUTCFullYear()}`; };

  // Un nombre qui défile jusqu'à sa nouvelle valeur (tout de suite si l'animation est refusée)
  const calme = matchMedia('(prefers-reduced-motion:reduce)');
  const compte = (el, fin) => {
    const debut = Number(el.textContent) || 0, t0 = performance.now();
    cancelAnimationFrame(el.anim);
    if (calme.matches || debut === fin) { el.textContent = fin; return; }
    const pas = t => {
      const k = Math.min((t - t0) / 500, 1);
      el.textContent = Math.round(debut + (fin - debut) * (1 - (1 - k) ** 3));
      if (k < 1) el.anim = requestAnimationFrame(pas);
    };
    el.anim = requestAnimationFrame(pas);
  };

  // Quand commencer la sèche
  for (const f of document.querySelectorAll('[data-outil]')) {
    const s = f.querySelector('select'), avis = f.querySelector('[data-avis]');
    const maj = () => {
      const show = Date.parse(s.value + 'T00:00:00Z'), reste = Math.floor((show - auj) / jour / 7);
      for (const b of f.querySelectorAll('[data-n]')) {
        const t = show - b.dataset.n * 7 * jour;
        b.textContent = fr(t);
        b.closest('li').classList.toggle('passe', t < auj);
      }
      compte(f.querySelector('[data-reste]'), Math.max(reste, 0));
      f.querySelector('.ligne').style.setProperty('--t', Math.max(reste, 1));
      avis.textContent = reste < 0 ? 'Ce show est passé, choisis-en un autre.'
        : reste < 16 ? `Il reste ${reste} semaines : trop court pour une sèche au naturel. Vise un show plus loin.`
        : reste < 30 ? `Il reste ${reste} semaines : ça peut passer si tu pars déjà assez sec. Sinon, prends un show plus loin.`
        : `Il reste ${reste} semaines : tu as de la marge, même pour une sèche longue.`;
    };
    f.addEventListener('submit', e => e.preventDefault());
    s.addEventListener('change', maj);
    maj();
  }

  // Un show passé quitte la liste de l'accueil
  for (const li of document.querySelectorAll('[data-fin]')) li.hidden = Date.parse(li.dataset.fin + 'T00:00:00Z') < auj;

  // Les 5 temps de la prépa, comme des stories : on glisse, ou on touche à gauche ou à droite
  for (const bloc of document.querySelectorAll('[data-stories]')) {
    const rail = bloc.querySelector('ol'), vues = [...rail.children];
    const barres = document.createElement('div');
    barres.className = 'segments';
    const boutons = vues.map((v, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `${i + 1} sur ${vues.length} : ${v.querySelector('h3').textContent}`);
      b.onclick = () => aller(i);
      barres.append(b);
      return b;
    });
    bloc.prepend(barres);
    const ici = () => Math.round(rail.scrollLeft / vues[0].offsetWidth) || 0;
    const aller = i => rail.scrollTo({ left: Math.max(0, Math.min(i, vues.length - 1)) * vues[0].offsetWidth, behavior: calme.matches ? 'auto' : 'smooth' });
    const maj = () => boutons.forEach((b, i) => { b.classList.toggle('vu', i <= ici()); b.toggleAttribute('aria-current', i === ici()); });
    rail.addEventListener('scroll', maj, { passive: true });
    rail.addEventListener('click', e => {
      const r = rail.getBoundingClientRect(), gauche = e.clientX - r.left < r.width / 3;
      aller(gauche ? ici() - 1 : (ici() + 1) % vues.length);
    });
    maj();
  }
}
