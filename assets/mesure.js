// Compte les visites sans cookie, sans identifiant et sans rien garder sur l'appareil du visiteur.
// Quatre faits, envoyés à la table stats de l'app : page vue et d'où elle vient, moitié lue, fin atteinte, clic utile.
// Deux pages vues par la même personne ne peuvent donc pas être reliées entre elles.
if (location.hostname === 'thelfmethod.com' && !navigator.webdriver) {
  const page = location.pathname;

  // La provenance se limite au nom du site d'avant (« google »), jamais à l'adresse complète.
  const provenance = () => {
    const lien = new URLSearchParams(location.search).get('source');
    if (lien) return lien.toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 30) || 'direct';
    let hote = '';
    try { hote = new URL(document.referrer).hostname; } catch { return 'direct'; }
    if (hote === location.hostname) return 'suite';
    if (hote === 'app.thelfmethod.com') return 'app';
    return hote.replace(/^(www|l|m|lm|out)\./, '').slice(0, 30);
  };
  const source = provenance();

  const envoie = (type, quoi) => fetch('https://cjxedjshafmjgrkhdaqp.supabase.co/rest/v1/stats', {
    method: 'POST',
    keepalive: true, // l'envoi se termine même si le clic change de page
    headers: {
      'Content-Type': 'application/json',
      Prefer: 'return=minimal',
      apikey: 'sb_publishable_sXd2wfy1_H2EcDejN0145g_DCqQgqy2', // clé publique, la même que dans l'app
    },
    body: JSON.stringify({ type, cible: `site-${quoi} ${page}`.slice(0, 40), source, role: 'visiteur' }),
  }).catch(() => {});

  const commence = () => {
    envoie('vue', 'vue');
    const paliers = [[0.5, 'moitie'], [0.9, 'fin']];
    const lit = () => {
      const lu = (scrollY + innerHeight) / document.documentElement.scrollHeight;
      while (paliers.length && lu >= paliers[0][0]) envoie('vue', paliers.shift()[1]);
      if (!paliers.length) removeEventListener('scroll', lit);
    };
    addEventListener('scroll', lit, { passive: true });
  };
  // Une page préparée d'avance par le navigateur ne compte que si elle est vraiment regardée.
  if (document.visibilityState === 'visible') commence();
  else document.addEventListener('visibilitychange', commence, { once: true });

  document.addEventListener('click', e => {
    const lien = e.target.closest('a[href]')?.href || '';
    if (lien.startsWith('https://app.thelfmethod.com/')) envoie('clic', lien.endsWith('#scene') ? 'test' : 'app');
    else if (lien.includes('instagram.com/leni_fit_')) envoie('clic', 'insta');
    else if (lien.startsWith('mailto:')) envoie('clic', 'mail');
  });
}
