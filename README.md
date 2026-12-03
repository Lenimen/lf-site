# Site public LF Coaching (thelfmethod.com)

Pages statiques pour Google et les IA : calendrier des compétitions naturelles, guide de la première compète, fédérations. Chaque page renvoie vers l'app (app.thelfmethod.com, dépôt lf-guide).

- `pages.py` : les textes (façon de parler de Leni). `data/calendrier.json` : les dates (copie filtrée du calendrier du projet LF ; « confirmé » = source officielle).
- `python3 build.py` génère `_site/` (HTML, sitemap.xml, robots.txt, llms.txt, JSON-LD schema.org, CNAME).
- Mise en ligne : `.github/workflows/pages.yml` à chaque push sur main.
- Mettre à jour le calendrier : recopier le fichier du projet dans `data/calendrier.json` (filtre dans l'historique), changer `updated` des pages touchées, push.
