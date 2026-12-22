# Site public LF Coaching (thelfmethod.com)

Pages statiques pour Google et les IA : calendrier des compétitions naturelles, guide de la première compète, fédérations. Chaque page renvoie vers l'app (app.thelfmethod.com, dépôt lf-guide).

- `pages.py` : les textes (façon de parler de Leni). `pages_phase2.py` : les pages filles (une par fédération, une par étape de la première compète), hors menu du haut. `data/calendrier.json` : les dates (copie filtrée du calendrier du projet LF ; « confirmé » = source officielle).
- `pages_vitrine.py` : le dessin de l'accueil et du guide (design du 22/12/2026). `assets/site.js` : confort seulement (calcul du début de sèche, étape en cours), tout se lit sans lui. Vidéos de Leni : `VIDEOS` dans `build.py`. Menu : 4 entrées au plus (`menu` dans pages.py), le reste dans le pied de page.
- `python3 build.py` génère `_site/` (HTML, sitemap.xml, robots.txt, llms.txt, JSON-LD schema.org, CNAME).
- Mise en ligne : `.github/workflows/pages.yml` à chaque push sur main.
- `python3 apercu.py sortie.html` : tout le site dans une seule page à relire (ajouter des chemins pour n'en montrer que quelques-uns).
- `python3 controle.py avant|apres|mails|indexnow` : contrôle du site, du domaine et des mails autour de la mise en ligne (ne modifie rien).
- Mettre à jour le calendrier : `python3 maj_calendrier.py <calendrier-competitions-naturelles.json du projet>`, changer `updated` des pages touchées, `python3 build.py`, push.
