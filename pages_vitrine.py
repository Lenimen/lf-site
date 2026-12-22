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
<section class="hero">
<div class="hero-txt">
<h1>Ta première compète en naturel : par où commencer</h1>
<p>Catégories, fédérations, tests, posing, durée d'une prépa : au début on n'y comprend rien, et c'est normal. Voilà l'ordre dans lequel je m'y prendrais.</p>
<dl class="faits"><div><dt>Sèche au naturel</dt><dd>16 à 30 semaines</dd></div><div><dt>Monter sur scène</dt><dd>275 à 535 €</dd></div></dl>
</div>
<div class="hero-img"><img src="/assets/photos/estrade-1170.webp" srcset="/assets/photos/estrade-640.webp 640w, /assets/photos/estrade-1170.webp 1170w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni en double biceps de face sur une estrade rouge" width="1170" height="1405" fetchpriority="high"></div>
</section>

<nav class="etapes" aria-label="Les 8 étapes"><a href="#categorie">Catégorie</a><a href="#federation">Fédération</a><a href="#date">Date</a><a href="#prepa">Prépa</a><a href="#posing">Posing</a><a href="#budget">Budget</a><a href="#jourj">Jour J</a><a href="#coach">Coach</a></nav>
{video_premiere}

<section class="bande" id="categorie">
<h2>1. Choisis ta catégorie</h2>
<p class="tete">Une catégorie, c'est un type de physique et une façon de le présenter. D'abord ton goût, ensuite ta ligne, puis ton niveau de masse.</p>
<div class="rail trois" tabindex="0" role="group" aria-label="Les trois catégories hommes">
<figure class="pose"><img src="/assets/photos/mp-face-374.webp" alt="Men's Physique, pose de face, une main sur la hanche" width="374" height="768" loading="lazy"><figcaption><strong>Men's Physique</strong>Short de scène. On regarde surtout le haut du corps : épaules larges, taille fine, forme en V. Le short cache une partie des cuisses, mais tes jambes comptent dans l'équilibre. Peu de poses.</figcaption></figure>
<figure class="pose"><img src="/assets/photos/cp-double-biceps-face-403.webp" alt="Classic Physique, double biceps de face" width="403" height="768" loading="lazy"><figcaption><strong>Classic Physique</strong>Lignes, proportions et taille fine, tout le corps est jugé. Poses classiques, avec ou sans vacuum selon la fédération. Va souvent aux physiques longilignes.</figcaption></figure>
<figure class="pose"><img src="/assets/photos/bb-double-biceps-face-403.webp" alt="Bodybuilding, double biceps de face" width="403" height="768" loading="lazy"><figcaption><strong>Bodybuilding</strong>Le plus de masse, de densité et de condition. Toutes les poses imposées, plus une routine libre. Va souvent aux physiques plus compacts.</figcaption></figure>
</div>
<details><summary>Les catégories femmes, et les noms qui piègent</summary>
<ul><li><strong>À la WNBF</strong>, de la moins à la plus musclée : Bikini, Figure, Fit Body, Women's Bodybuilding.</li>
<li><strong>À la NPC</strong> : Fit Model, Bikini, Wellness (bas du corps plus développé), Figure, Women's Physique, Women's Bodybuilding.</li></ul>
<p>Attention aux faux amis : le Fit Body de la WNBF est très musclé, le Fit Model de la NPC est la catégorie la moins musclée. Et la WNBF n'a pas de Wellness.</p></details>
<details><summary>J'ai un bas du corps en retard, ou je débute</summary>
<p>Un bas du corps en retard se travaille, il ne choisit pas ta catégorie à ta place. Il existe aussi des classes junior, masters, débutants : elles te mettent face à des athlètes comparables. Les noms changent un peu d'une fédération à l'autre : lis toujours le règlement de la tienne.</p></details>
<a class="lien" href="/premiere-competition/categories/">Les catégories en détail {fleche}</a>
</section>

<section class="bande claire" id="federation">
<h2>2. Choisis ta fédération</h2>
<p class="tete">Toutes les fédérations dites naturelles ne testent pas de la même façon. C'est la première chose à regarder, avant la date et le lieu. Trois questions à poser :</p>
<ul class="questions">
<li><strong>Qui est testé ?</strong>Tout le monde, ou seulement les vainqueurs.</li>
<li><strong>Comment ?</strong>Polygraphe, urine, ou les deux.</li>
<li><strong>Depuis quand ?</strong>Combien de temps il faut être sans produit.</li>
</ul>
<a class="lien" href="/federations/">Les réponses, fédération par fédération {fleche}</a>
</section>

<section class="bande" id="date">
<div class="deux">
<div><h2>3. Choisis ta date</h2>
<p>Prends un show, puis compte à rebours. Prévois toujours plus large que trop court : arriver prêt en avance, c'est arriver serein.</p>
<a class="lien" href="/premiere-competition/combien-de-temps/">La durée d'une prépa {fleche}</a></div>
{outil_date}
</div>
</section>

<section class="moitie sombre" id="prepa">
<img src="/assets/photos/rowing-1000.webp" srcset="/assets/photos/rowing-480.webp 480w, /assets/photos/rowing-1000.webp 1000w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni en rowing poitrine appuyée à la salle" width="1000" height="1244" loading="lazy">
<div>
<h2>4. Le déroulé d'une prépa</h2>
<ol class="frise">
<li><strong>La construction</strong>Tu prends du muscle, avec un programme, un carnet de séance et une alimentation suivie. Si tu veux concourir, tu es sérieux toute l'année.</li>
<li><strong>La sèche</strong>16 à 30 semaines selon ton point de départ, avec des pauses de diète et des phases où on remonte les calories si besoin.</li>
<li><strong>Les dernières semaines</strong>Idéalement tu es prêt en avance : tu remontes un peu les calories, tu évacues la fatigue.</li>
<li><strong>Le jour J</strong>Tu passes devant les juges, puis les finales. Le test antidopage se fait avant, pendant ou après, selon la fédération.</li>
<li><strong>L'après</strong>Tu remontes les calories avec un plan. Récupérer prend souvent plusieurs mois, et ça se prépare autant que la sèche.</li>
</ol>
<p>La faim et la fatigue font partie d'une fin de sèche. Mais une prépa s'adapte à ton emploi du temps, pas l'inverse. Le plan précis (calories, cardio, dernière semaine), c'est du cas par cas.</p>
</div>
</section>

<section class="moitie inverse" id="posing">
<img src="/assets/photos/posing-profil-900.webp" srcset="/assets/photos/posing-profil-480.webp 480w, /assets/photos/posing-profil-900.webp 900w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni en side chest, de profil sur fond noir" width="900" height="1121" loading="lazy">
<div>
<h2>5. Le posing</h2>
<p class="tete">Sur scène, on ne juge pas ton physique, on juge ce que tu en montres.</p>
<p>Le posing demande des mois : poses imposées, transitions, routine libre, tenir les poses sous la fatigue. Commence aujourd'hui, pas à 8 semaines du show. 10 minutes après chaque séance, filme-toi, fais-toi corriger.</p>
<a class="lien" href="/premiere-competition/posing/">Quoi travailler, et quand {fleche}</a>
</div>
</section>

<section class="bande claire" id="budget">
<h2>6. Le budget réel</h2>
<p class="tete">Pour monter sur scène, prends 400 € comme repère.</p>
<table class="barres"><thead><tr><th>Poste</th><th>Prix indicatif</th></tr></thead><tbody>
<tr><td>Licence de la fédération</td><td style="--a:50;--b:100">50 à 100 €</td></tr>
<tr><td>Inscription, par catégorie</td><td style="--a:100;--b:185">100 à 185 €</td></tr>
<tr><td>Test antidopage</td><td style="--a:45;--b:100">45 à 100 €</td></tr>
<tr><td>Tan</td><td style="--a:80;--b:150">80 à 150 €</td></tr>
</tbody><tfoot><tr><td>Total</td><td>275 à 535 €</td></tr></tfoot></table>
<p>Ce qu'on oublie : une 2e catégorie, le trajet, l'hôtel, la tenue de scène. Avec ça, compte plutôt 600 à 1 000 € par show.</p>
<a class="lien" href="/premiere-competition/budget/">Le budget en détail {fleche}</a>
</section>

<section class="moitie sombre" id="jourj">
<img src="/assets/photos/coulisses-900.webp" srcset="/assets/photos/coulisses-480.webp 480w, /assets/photos/coulisses-900.webp 900w" sizes="(max-width:800px) 100vw, 50vw" alt="Leni de dos dans les coulisses d'un show, tan posé" width="900" height="1200" loading="lazy">
<div>
<h2>7. Le jour J</h2>
<ol class="frise">
<li><strong>Enregistrement</strong>Avec la pesée ou la mesure.</li>
<li><strong>Tan</strong></li>
<li><strong>Préjugements</strong>Les comparaisons.</li>
<li><strong>Finales</strong>La routine, puis la remise des prix.</li>
</ol>
<p>Les horaires changent d'un show à l'autre : lis le programme envoyé par l'organisateur et arrive tôt. Le polygraphe, lui, se passe souvent les jours d'avant : à la WNBF France, il se fait avant le show et reste valable 6 semaines.</p>
<a class="lien" href="/premiere-competition/jour-j/">Le jour J en détail {fleche}</a>
</div>
</section>

<section class="bande" id="coach">
<h2>8. Choisir un coach</h2>
<div class="deux egal">
<div><h3>Les questions à lui poser</h3>
<ul class="coches"><li>A-t-il déjà concouru ou préparé des athlètes en fédération naturelle testée ?</li><li>Comment se passe le suivi, et en combien de temps il répond ?</li><li>Qui corrige ton posing ?</li><li>Le plan s'adapte-t-il à ton emploi du temps et à ton matériel ?</li><li>T'explique-t-il le pourquoi de chaque décision ?</li><li>Que se passe-t-il après la scène ?</li></ul></div>
<div><h3>À fuir</h3>
<ul class="croix"><li>Une date ou un résultat promis sans avoir vu ton physique</li><li>Un plan identique pour tout le monde</li><li>Aucune question sur ta santé ou ton quotidien</li></ul>
<a class="lien" href="/accompagnement/">Comment moi je travaille {fleche}</a></div>
</div>
</section>

<section class="bande claire">{faq}</section>

<section class="final">
<h2>Ta feuille de route en 3 minutes</h2>
<p>Dans l'app, tu réponds aux questions et tu repars avec ta catégorie probable, ta fédération, une échéance réaliste avec des shows aux dates vérifiées, et tes prochaines étapes.</p>
<a class="btn clair" href="{app}/?source=site-premiere-competition#scene">Fais le test gratuit</a>
</section>
"""

CORPS = {"/": ACCUEIL, "/premiere-competition/": PREMIERE}
