// Confort seulement : sans ce fichier, tout le texte et les dates restent lisibles.
{
  const mois = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
  const jour = 864e5;
  const n0 = new Date(), auj = Date.UTC(n0.getFullYear(), n0.getMonth(), n0.getDate());
  const fr = t => { const d = new Date(t); return `${d.getUTCDate()} ${mois[d.getUTCMonth()]} ${d.getUTCFullYear()}`; };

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

  // L'étape en cours s'allume dans la barre du guide
  const barre = document.querySelector('.etapes');
  if (barre && 'IntersectionObserver' in window) {
    const liens = new Map([...barre.querySelectorAll('a')].map(a => [a.getAttribute('href').split(/#|--/).pop(), a]));
    const vu = new IntersectionObserver(es => {
      for (const e of es) if (e.isIntersecting) {
        for (const a of liens.values()) a.removeAttribute('aria-current');
        const a = liens.get(e.target.id.split('--').pop());
        a.setAttribute('aria-current', 'true');
        barre.scrollTo({ left: a.offsetLeft - barre.clientWidth / 2 + a.offsetWidth / 2, behavior: 'smooth' });
      }
    }, { rootMargin: '-25% 0px -70% 0px' });
    for (const s of document.querySelectorAll('section[id]')) if (liens.has(s.id.split('--').pop())) vu.observe(s);
  }
}
