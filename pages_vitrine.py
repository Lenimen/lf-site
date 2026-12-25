# Pages « vitrine » du site : l'accueil et la première compète (design du 22/12/2026).
# Elles dessinent leur propre haut de page ("pleine": True). Titres, descriptions et FAQ restent dans pages.py.
# Mêmes règles que pages.py : façon de parler de Leni, pas d'accolade littérale, le comment reste dans le coaching.
# Champs en plus : {fleche} (icône), {outil_date} (calcul du début de sèche), {prochains} (shows BE et FR),
# {video_accueil}, {video_premiere} (voir VIDEOS dans build.py).

ACCUEIL = """
<section class="hero">
<div class="hero-txt">
<h1>Bodybuilding naturel : prépare ta première scène</h1>
<p>Je suis Leni, athlète naturel en compétition et coach. Ici tu trouves ce que j'aurais voulu avoir avant ma première compète : les dates, les fédérations, les étapes.</p>
<div class="actions"><a class="btn clair" href="{app}/?source=site-accueil#scene">Fais le test gratuit</a><a class="btn contour" href="/competitions-naturelles/">Voir le calendrier 2027</a></div>
</div>
<div class="hero-img"><img src="/assets/photos/scene-wnbf-1000.webp" srcset="/assets/photos/scene-wnbf-640.webp 640w, /assets/photos/scene-wnbf-1000.webp 1000w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni Fauconnier sur la scène de la WNBF, en Men's Physique" width="1000" height="1300" fetchpriority="high"></div>
</section>

<section class="moitie inverse">
{video_accueil}
<div>
<h2>Je monte sur scène aussi</h2>
<ul class="places">
<li><b>1er</b><span>Men's Physique Junior<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>1er</b><span>New Face, Men's Physique<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>3e</b><span>Men's Physique Open<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>4e</b><span>Junior Bodybuilding<small>WNBF Belgium 2024</small></span></li>
</ul>
<p>Formé EREPS niveau 4 et NASM. La saison 2027 est en préparation.</p>
<a class="lien" href="/a-propos/">Qui je suis {fleche}</a>
</div>
</section>

<section class="bande">
<div class="deux">
<div><h2>Quand commencer ta sèche ?</h2>
<p>Au naturel, compte 16 à 30 semaines selon ton taux de gras de départ et ton expérience. Choisis un show, tu vois tes dates.</p></div>
{outil_date}
</div>
</section>

<section class="bande sans-haut">
<div class="titre-ligne"><h2>Ta première compète, dans l'ordre</h2><a class="lien" href="/premiere-competition/">Tout le guide {fleche}</a></div>
<div class="rail" tabindex="0" role="group" aria-label="Les étapes de la première compète">
<a class="photo" href="/premiere-competition/categories/"><img src="/assets/photos/mp-face-374.webp" alt="" width="374" height="768" loading="lazy"><strong>Ta catégorie</strong><span>Ce qu'on juge, et comment choisir</span></a>
<a class="photo" href="/federations/"><img src="/assets/photos/podium-222.webp" alt="" width="222" height="365" loading="lazy"><strong>Ta fédération</strong><span>Qui teste, comment, depuis quand</span></a>
<a class="photo" href="/premiere-competition/combien-de-temps/"><img src="/assets/photos/poulie-480.webp" alt="" width="480" height="597" loading="lazy"><strong>La durée</strong><span>16 à 30 semaines de sèche</span></a>
<a class="photo" href="/premiere-competition/posing/"><img src="/assets/photos/posing-profil-480.webp" alt="" width="480" height="598" loading="lazy"><strong>Le posing</strong><span>Des mois, pas 8 semaines</span></a>
<a class="photo" href="/premiere-competition/budget/"><img src="/assets/photos/medailles-480.webp" alt="" width="480" height="744" loading="lazy"><strong>Le budget</strong><span>275 à 535 € pour monter sur scène</span></a>
<a class="photo" href="/premiere-competition/jour-j/"><img src="/assets/photos/coulisses-480.webp" alt="" width="480" height="640" loading="lazy"><strong>Le jour J</strong><span>De l'enregistrement aux finales</span></a>
</div>
</section>

<section class="bande claire">
<div class="titre-ligne"><h2>Les shows confirmés en Belgique et en France</h2><a class="lien" href="/competitions-naturelles/">Tout le calendrier {fleche}</a></div>
{prochains}
</section>

<section class="moitie sombre">
<img src="/assets/photos/salle-1000.webp" srcset="/assets/photos/salle-480.webp 480w, /assets/photos/salle-1000.webp 1000w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni debout dans une salle de musculation" width="1000" height="1252" loading="lazy">
<div>
<h2>Le coaching</h2>
<p>J'accompagne des pratiquants naturels, de la construction jusqu'à la scène.</p>
<ul class="coches">
<li>Un programme et une diète à toi</li>
<li>Un bilan chaque semaine, je te réponds en vidéo</li>
<li>Tes exécutions et ton posing corrigés en vidéo</li>
<li>Ta catégorie, ta fédération, ta date</li>
</ul>
<p>C'est payant, et on commence toujours par un appel pour voir si ça colle.</p>
<a class="btn clair" href="/accompagnement/">Voir l'accompagnement</a>
</div>
</section>

<section class="final">
<h2>Es-tu prêt à faire une compétition ?</h2>
<p>Trois minutes de questions. Tu vois où tu en es et ce qu'il te manque.</p>
<a class="btn clair" href="{app}/?source=site-accueil#scene">Fais le test gratuit</a>
</section>
"""

PREMIERE = """
<section class="plein">
<img src="/assets/photos/estrade-1170.webp" srcset="/assets/photos/estrade-640.webp 640w, /assets/photos/estrade-1170.webp 1170w" sizes="(max-width:800px) 130vw, 60vw" alt="Leni en double biceps de face sur une estrade rouge" width="1170" height="1405" fetchpriority="high">
<div>
<h1>Ta première compète</h1>
<dl class="faits"><div><dt>Sèche</dt><dd>16 à 30 semaines</dd></div><div><dt>Pour monter sur scène</dt><dd>275 à 535 €</dd></div></dl>
<a class="btn clair" href="#categorie">Choisir ma catégorie</a>
</div>
</section>

<section class="pas sombre" id="categorie">
<h2>Ta catégorie</h2>
<fieldset class="choix corps">
<legend class="cache">Touche une catégorie pour changer de tenue</legend>
<div class="onglets"><label><input type="radio" name="cat" value="mp" checked>Men's Physique</label><label><input type="radio" name="cat" value="cp">Classic</label><label><input type="radio" name="cat" value="bb">Bodybuilding</label></div>
<div class="scene">
<img src="/assets/photos/mp-face-374.webp" data-v="mp" alt="Men's Physique, pose de face, une main sur la hanche" width="374" height="766" loading="lazy">
<img src="/assets/photos/cp-double-biceps-face-403.webp" data-v="cp" alt="Classic Physique, double biceps de face" width="403" height="768" loading="lazy">
<img src="/assets/photos/bb-double-biceps-face-403.webp" data-v="bb" alt="Bodybuilding, double biceps de face" width="403" height="768" loading="lazy">
</div>
<div class="fiche" data-v="mp"><h3>Le haut du corps</h3><p>Épaules larges, taille fine. Short de scène et peu de poses.</p></div>
<div class="fiche" data-v="cp"><h3>La ligne</h3><p>Proportions et taille fine, tout le corps est jugé. Poses classiques.</p></div>
<div class="fiche" data-v="bb"><h3>La masse</h3><p>Masse, densité, condition. Poses imposées et routine libre.</p></div>
</fieldset>
<details><summary>Comment choisir, et les catégories femmes</summary>
<p>Une catégorie, c'est un type de physique et une façon de le présenter. D'abord ton goût, ensuite ta ligne, puis ton niveau de masse. Le Classic va souvent aux physiques longilignes, avec ou sans vacuum selon la fédération ; le Bodybuilding aux physiques plus compacts.</p>
<p>Un bas du corps en retard se travaille, il ne choisit pas ta catégorie à ta place. En Men's Physique, le short cache une partie des cuisses, mais tes jambes comptent dans l'équilibre.</p>
<ul><li><strong>Femmes, à la WNBF</strong>, de la moins à la plus musclée : Bikini, Figure, Fit Body, Women's Bodybuilding.</li>
<li><strong>Femmes, à la NPC</strong> : Fit Model, Bikini, Wellness (bas du corps plus développé), Figure, Women's Physique, Women's Bodybuilding.</li></ul>
<p>Attention aux faux amis : le Fit Body de la WNBF est très musclé, le Fit Model de la NPC est la catégorie la moins musclée. Et la WNBF n'a pas de Wellness.</p>
<p>Il existe aussi des classes junior, masters, débutants : elles te mettent face à des athlètes comparables. Les noms changent un peu d'une fédération à l'autre : lis toujours le règlement de la tienne.</p>
<a class="lien" href="/premiere-competition/categories/">Les catégories en détail {fleche}</a></details>
</section>

<section class="pas" id="federation">
<h2>Ta fédération</h2>
<p class="tete">Elles se disent toutes naturelles. Elles ne testent pas pareil.</p>
<fieldset class="choix">
<legend class="cache">Comparer les fédérations</legend>
<div class="onglets"><label><input type="radio" name="fed" value="wnbf" checked>WNBF</label><label><input type="radio" name="fed" value="npc">NPC</label><label><input type="radio" name="fed" value="ncobb">NCOBB</label><label><input type="radio" name="fed" value="afbbn">AFBBN</label></div>
<dl class="fiche tests" data-v="wnbf"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">10 ans</dd></div><div><dt>Comment</dt><dd>Polygraphe, urine</dd></div><div><dt>Qui</dt><dd>En France, tout le monde</dd></div></dl>
<dl class="fiche tests" data-v="npc"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">3 ans</dd></div><div><dt>Comment, en Europe</dt><dd>Urine ou sang</dd></div><div><dt>Qui</dt><dd>Surtout les vainqueurs</dd></div></dl>
<dl class="fiche tests" data-v="ncobb"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">Pas précisé</dd></div><div><dt>Comment</dt><dd>Labos accrédités AMA</dd></div><div><dt>Qui</dt><dd>Pas précisé</dd></div></dl>
<dl class="fiche tests" data-v="afbbn"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">Pas écrit</dd></div><div><dt>Amateurs</dt><dd>Contrôle en cas de doute</dd></div><div><dt>Pros</dt><dd>Contrôle obligatoire</dd></div></dl>
</fieldset>
<details><summary>Quoi demander avant de t'inscrire</summary>
<p>Toutes les fédérations dites naturelles ne testent pas de la même façon. C'est la première chose à regarder, avant la date et le lieu. Trois questions à poser :</p>
<ul><li><strong>Qui est testé ?</strong> Tout le monde, ou seulement les vainqueurs.</li><li><strong>Comment ?</strong> Polygraphe, urine, ou les deux.</li><li><strong>Depuis quand ?</strong> Combien de temps il faut être sans produit.</li></ul>
<p>Relevé au 22 décembre 2026. En Belgique, la WNBF teste par urine, polygraphe ou les deux, sans dire si tout le monde y passe.</p>
<a class="lien" href="/federations/">Les sources, fédération par fédération {fleche}</a></details>
</section>

<section class="pas claire" id="date">
<h2>Ta date</h2>
{outil_date}
<details><summary>Prévoir assez large</summary>
<p>Prends un show, puis compte à rebours. Prévois toujours plus large que trop court : arriver prêt en avance, c'est arriver serein.</p>
<a class="lien" href="/premiere-competition/combien-de-temps/">La durée d'une prépa {fleche}</a></details>
</section>

<section class="pas sombre" id="prepa">
<h2>Ta prépa en 5 temps</h2>
<div class="stories" data-stories>
<ol tabindex="0" aria-label="Les 5 temps d'une prépa">
<li><img src="/assets/photos/rowing-1000.webp" srcset="/assets/photos/rowing-480.webp 480w, /assets/photos/rowing-1000.webp 1000w" sizes="(max-width:800px) 100vw, 460px" alt="Leni en rowing poitrine appuyée à la salle" width="1000" height="1244" loading="lazy"><div><h3>Construire</h3><p>Du muscle, un carnet, une diète suivie. Toute l'année.</p></div></li>
<li><img src="/assets/photos/poulie-480.webp" alt="Leni de dos, tirage à la poulie" width="480" height="597" loading="lazy"><div><h3>Sécher</h3><p>16 à 30 semaines, avec des pauses.</p></div></li>
<li><img src="/assets/photos/coulisses-900.webp" srcset="/assets/photos/coulisses-480.webp 480w, /assets/photos/coulisses-900.webp 900w" sizes="(max-width:800px) 100vw, 460px" alt="Leni de dos dans les coulisses d'un show, tan posé" width="900" height="1200" loading="lazy"><div><h3>Lever le pied</h3><p>Prêt en avance, tu évacues la fatigue.</p></div></li>
<li><img src="/assets/photos/scene-wnbf-1000.webp" srcset="/assets/photos/scene-wnbf-640.webp 640w, /assets/photos/scene-wnbf-1000.webp 1000w" sizes="(max-width:800px) 100vw, 460px" alt="Leni Fauconnier sur la scène de la WNBF, en Men's Physique" width="1000" height="1300" loading="lazy"><div><h3>Monter sur scène</h3><p>Tan, préjugements, finales.</p></div></li>
<li><img src="/assets/photos/trophee-900.webp" srcset="/assets/photos/trophee-480.webp 480w, /assets/photos/trophee-900.webp 900w" sizes="(max-width:800px) 100vw, 460px" alt="Leni avec son trophée et ses médailles" width="900" height="893" loading="lazy"><div><h3>Remonter</h3><p>L'après se prépare autant que la sèche.</p></div></li>
</ol>
</div>
<details id="jourj"><summary>Le déroulé complet, et le jour J</summary>
<ul><li><strong>La construction.</strong> Tu prends du muscle, avec un programme, un carnet de séance et une alimentation suivie. Si tu veux concourir, tu es sérieux toute l'année.</li>
<li><strong>La sèche.</strong> 16 à 30 semaines selon ton point de départ, avec des pauses de diète et des phases où on remonte les calories si besoin.</li>
<li><strong>Les dernières semaines.</strong> Idéalement tu es prêt en avance : tu remontes un peu les calories, tu évacues la fatigue.</li>
<li><strong>Le jour J.</strong> Enregistrement avec la pesée ou la mesure, tan, préjugements (les comparaisons), puis finales : la routine et la remise des prix. Le test antidopage se fait avant, pendant ou après, selon la fédération.</li>
<li><strong>L'après.</strong> Tu remontes les calories avec un plan. Récupérer prend souvent plusieurs mois.</li></ul>
<p>La faim et la fatigue font partie d'une fin de sèche. Mais une prépa s'adapte à ton emploi du temps, pas l'inverse. Le plan précis (calories, cardio, dernière semaine), c'est du cas par cas.</p>
<p>Les horaires changent d'un show à l'autre : lis le programme envoyé par l'organisateur et arrive tôt. Le polygraphe, lui, se passe souvent les jours d'avant : à la WNBF France, il se fait avant le show et reste valable 6 semaines.</p>
<a class="lien" href="/premiere-competition/jour-j/">Le jour J en détail {fleche}</a></details>
</section>

<section class="plein bas" id="posing">
<img src="/assets/photos/posing-profil-900.webp" srcset="/assets/photos/posing-profil-480.webp 480w, /assets/photos/posing-profil-900.webp 900w" sizes="(max-width:800px) 130vw, 60vw" alt="Leni en side chest, de profil sur fond noir" width="900" height="1121" loading="lazy">
<div>
<h2>Sur scène, on juge ce que tu montres</h2>
<p>Ton posing : 10 minutes après chaque séance, dès aujourd'hui.</p>
<details><summary>Quoi travailler</summary>
<p>Le posing demande des mois : poses imposées, transitions, routine libre, tenir les poses sous la fatigue. Commence aujourd'hui, pas à 8 semaines du show. Filme-toi, fais-toi corriger.</p>
<a class="lien" href="/premiere-competition/posing/">Quoi travailler, et quand {fleche}</a></details>
</div>
</section>

<section class="pas" id="budget">
<h2>Ton budget</h2>
<fieldset class="choix budget">
<legend class="cache">Ce que tu comptes</legend>
<div class="onglets"><label><input type="radio" name="bud" value="scene" checked>Juste la scène</label><label><input type="radio" name="bud" value="tout">Tout compris</label></div>
<p class="fiche somme" data-v="scene">275 à 535 €</p>
<p class="fiche somme" data-v="tout">600 à 1 000 €</p>
<table class="barres"><thead class="cache"><tr><th>Poste</th><th>Prix indicatif</th></tr></thead><tbody>
<tr><td>Inscription</td><td style="--a:100;--b:185">100 à 185 €</td></tr>
<tr><td>Tan</td><td style="--a:80;--b:150">80 à 150 €</td></tr>
<tr><td>Licence</td><td style="--a:50;--b:100">50 à 100 €</td></tr>
<tr><td>Antidopage</td><td style="--a:45;--b:100">45 à 100 €</td></tr>
</tbody></table>
<p class="fiche plus" data-v="tout">Plus le trajet, l'hôtel, la tenue et une 2e catégorie.</p>
</fieldset>
<details><summary>Ce qu'on oublie de compter</summary>
<p>Pour monter sur scène, prends 400 € comme repère. L'inscription se paie par catégorie. Avec une 2e catégorie, le trajet, l'hôtel et la tenue de scène, compte plutôt 600 à 1 000 € par show.</p>
<a class="lien" href="/premiere-competition/budget/">Le budget en détail {fleche}</a></details>
</section>
{video_premiere}

<section class="final">
<h2>Et toi, t'en es où ?</h2>
<p>3 minutes de questions. Tu repars avec ta catégorie probable, ta fédération et une date réaliste.</p>
<a class="btn clair" href="{app}/?source=site-premiere-competition#scene">Fais le test gratuit</a>
</section>

<section class="pas claire" id="coach">
{faq}
<details><summary>Comment choisir un coach ?</summary>
<p>Demande-lui :</p>
<ul><li>A-t-il déjà concouru ou préparé des athlètes en fédération naturelle testée ?</li><li>Comment se passe le suivi, et en combien de temps il répond ?</li><li>Qui corrige ton posing ?</li><li>Le plan s'adapte-t-il à ton emploi du temps et à ton matériel ?</li><li>T'explique-t-il le pourquoi de chaque décision ?</li><li>Que se passe-t-il après la scène ?</li></ul>
<p>À fuir : une date ou un résultat promis sans avoir vu ton physique, un plan identique pour tout le monde, aucune question sur ta santé ou ton quotidien.</p>
<a class="lien" href="/accompagnement/">Comment moi je travaille {fleche}</a></details>
</section>
"""

CORPS = {"/": ACCUEIL, "/premiere-competition/": PREMIERE}
