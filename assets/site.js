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
    const duree = () => Number(f.querySelector('[name=depart]:checked')?.value) || 0;
    const maj = () => {
      const n = duree(), debut = f.querySelector('[data-n]');
      if (n) { debut.dataset.n = n; f.querySelector('.ligne').style.setProperty('--n', n); }
      const show = Date.parse(s.value + 'T00:00:00Z'), reste = Math.floor((show - auj) / jour / 7);
      for (const b of f.querySelectorAll('[data-n]')) {
        const t = show - b.dataset.n * 7 * jour;
        b.textContent = fr(t);
        b.closest('li').classList.toggle('passe', t < auj);
      }
      compte(f.querySelector('[data-reste]'), Math.max(reste, 0));
      f.querySelector('.ligne').style.setProperty('--t', Math.max(reste, 1));
      avis.textContent = n && reste >= n ? `Il te reste ${reste - n} semaines avant de commencer. Construis, et lance ton posing.`
        : n && reste >= 0 ? `Il manque ${n - reste} semaines pour ${n} semaines de sèche. Prends un show plus loin.`
        : reste < 0 ? 'Ce show est passé, choisis-en un autre.'
        : reste < 16 ? `Il reste ${reste} semaines : trop court pour une sèche au naturel. Vise un show plus loin.`
        : reste < 30 ? `Il reste ${reste} semaines : ça peut passer si tu pars déjà assez sec. Sinon, prends un show plus loin.`
        : `Il reste ${reste} semaines : tu as de la marge, même pour une sèche longue.`;
    };
    f.addEventListener('submit', e => e.preventDefault());
    f.addEventListener('change', maj);
    maj();
  }

  // Un show passé quitte les listes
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

  // Le calendrier : chaque frise se remet à la date du jour, et un mois vide se cache
  for (const cal of document.querySelectorAll('[data-cal]')) {
    for (const d of cal.querySelectorAll('[data-show]')) {
      const reste = Math.floor((Date.parse(d.dataset.show + 'T00:00:00Z') - auj) / jour / 7);
      d.classList.toggle('tard', reste < 16);
      d.querySelector('.ligne')?.style.setProperty('--t', Math.max(reste, 1));
      const nb = d.querySelector('[data-reste]');
      if (nb) nb.textContent = Math.max(reste, 0);
      for (const li of d.querySelectorAll('[data-j]')) li.classList.toggle('passe', Date.parse(li.dataset.j + 'T00:00:00Z') < auj);
    }
    const range = () => {
      for (const m of cal.querySelectorAll('.mois')) {
        m.style.display = '';
        if (![...m.querySelectorAll('.show')].some(d => getComputedStyle(d).display !== 'none')) m.style.display = 'none';
      }
    };
    cal.addEventListener('change', range);
    range();
  }

  // Le budget : les frais fixes, plus ce que la personne ajoute. Le coach est montré à part.
  for (const f of document.querySelectorAll('[data-budget]')) {
    const total = f.querySelector('[data-total]'), mot = f.querySelector('[data-note]'), base = mot.textContent;
    const eur = n => String(n).replace(/\B(?=(\d{3})+$)/g, '\u00a0') + '\u00a0€';
    const lit = e => Math.max(0, Math.min(99999, Math.round(Number(e.value) || 0)));
    f.addEventListener('submit', e => e.preventDefault());
    f.addEventListener('input', () => {
      const champs = [...f.querySelectorAll('input')], coach = lit(f.querySelector('[data-coach]'));
      const plus = champs.reduce((t, e) => t + lit(e), 0), min = Number(f.dataset.min) + plus, max = Number(f.dataset.max) + plus;
      total.textContent = eur(min).slice(0, -2) + ' à ' + eur(max);
      mot.textContent = !plus ? base : coach ? `Dont ${eur(coach)} de coach. Le show seul : ${eur(min - coach).slice(0, -2)} à ${eur(max - coach)}.` : 'Tout compris, pour ce show. Prends le haut de la fourchette.';
    });
  }

  // Les listes à cocher restent cochées sur ce téléphone
  for (const f of document.querySelectorAll('[data-cases]')) {
    const cases = [...f.querySelectorAll('input')], cle = 'lf-' + f.dataset.cases;
    let garde = [];
    try { garde = JSON.parse(localStorage.getItem(cle)) || []; } catch { /* stockage refusé : la liste marche quand même */ }
    const maj = () => { f.querySelector('[data-fait]').textContent = `${cases.filter(c => c.checked).length}/${cases.length}`; };
    cases.forEach((c, i) => { c.checked = garde.includes(i); });
    f.addEventListener('change', () => {
      maj();
      try { localStorage.setItem(cle, JSON.stringify(cases.flatMap((c, i) => c.checked ? [i] : []))); } catch { /* idem */ }
    });
    maj();
  }

  // Le posing : 20 secondes par pose, puis la suivante, écran allumé
  for (const bloc of document.querySelectorAll('[data-posing]')) {
    const go = bloc.querySelector('[data-go]'), chrono = bloc.querySelector('.chrono'), sec = bloc.querySelector('[data-sec]'), nom = bloc.querySelector('[data-pose]');
    const depart = go.textContent;
    let tic = 0, verrou = null, vues = [], i = 0, reste = 20;
    const stop = fini => {
      clearInterval(tic); tic = 0;
      verrou?.release().catch(() => {}); verrou = null;
      bloc.classList.remove('court');
      go.textContent = fini ? 'Refaire un tour' : depart;
      if (fini) { nom.textContent = 'Fini. Reviens demain.'; sec.textContent = '✓'; } else chrono.hidden = true;
    };
    const montre = () => {
      vues.forEach((v, k) => v.classList.toggle('la', k === i));
      const rail = vues[i].parentElement;
      rail.scrollTo({ left: vues[i].offsetLeft - rail.offsetLeft - (rail.offsetWidth - vues[i].offsetWidth) / 2, behavior: calme.matches ? 'auto' : 'smooth' });
      nom.textContent = `${i + 1}/${vues.length} · ${vues[i].querySelector('span').textContent}`;
    };
    go.addEventListener('click', async () => {
      if (tic) return stop();
      vues = [...bloc.querySelectorAll('.defile')].find(l => l.offsetParent).querySelectorAll('li');
      i = 0; reste = 20;
      chrono.hidden = false; sec.textContent = reste; go.textContent = 'Arrêter';
      bloc.classList.add('court');
      chrono.style.setProperty('--p', '0%');
      montre();
      go.scrollIntoView({ block: 'start', behavior: calme.matches ? 'auto' : 'smooth' });
      tic = setInterval(() => {
        reste -= 1;
        if (!reste) {
          i += 1; reste = 20;
          if (i === vues.length) { chrono.style.setProperty('--p', '100%'); return stop(true); }
          montre();
        }
        sec.textContent = reste;
        chrono.style.setProperty('--p', `${((20 - reste) / 20) * 100}%`);
      }, 1000);
      try { verrou = await navigator.wakeLock?.request('screen'); if (!tic) { verrou?.release(); verrou = null; } } catch { /* refusé : l'écran suit son réglage */ }
    });
    bloc.addEventListener('change', () => { if (tic) stop(); else chrono.hidden = true; });
  }
}
