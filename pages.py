# Textes des pages du site thelfmethod.com.
# Façon de parler de Leni : tutoiement, phrases courtes, pas de ton pub, pas de tiret cadratin.
# Les champs body sont formatés par build.py : {calendar}, {releve}, {n_conf}, {n_tot}, {cta_point}, {cta_guide}, {app}.
# Ne jamais mettre d'accolade littérale dans un body.
# Le gratuit dit quoi viser et quand ; le comment (plan de prépa, calories, peak week) reste dans le coaching.

PAGES = [
    {
        "path": "/",
        "nav": "Accueil",
        "title": "Coach bodybuilding naturel en ligne · LF Coaching",
        "description": "Coaching en ligne en bodybuilding naturel avec Leni Fauconnier : calendrier des compétitions naturelles en France et en Belgique, guide de la première compète, fédérations.",
        "h1": "Bodybuilding naturel : prépare ta première scène",
        "lead": "Je suis Leni, athlète naturel en compétition et coach. Ici tu trouves ce que j'aurais voulu avoir avant ma première compète : les dates, les fédérations, les étapes.",
        "body": """
<div class="cards">
<a class="card" href="/competitions-naturelles/"><strong>Calendrier 2027</strong><span>Les compétitions naturelles en Belgique, en France et pas loin, avec la source de chaque date.</span></a>
<a class="card" href="/premiere-competition/"><strong>Ta première compète</strong><span>Catégorie, fédération, durée de prépa, budget, jour J : tout dans l'ordre.</span></a>
<a class="card" href="/test-pret-competition/"><strong>Es-tu prêt ?</strong><span>Le test gratuit : de pratiquant à athlète, où tu en es et ce qu'il te manque.</span></a>
<a class="card" href="/federations/"><strong>Les fédérations</strong><span>WNBF, NPC Natural, AFBBN, NCOBB, INBA : qui teste, comment, et depuis combien de temps.</span></a>
<a class="card" href="/bodybuilding-naturel/"><strong>Le naturel, c'est quoi</strong><span>Les tests, ce qu'on peut viser, et pourquoi c'est un sport à part.</span></a>
</div>
<h2>Tu veux savoir où tu en es ?</h2>
<p>Dans l'app, tu réponds à quelques questions et tu vois si tu es prêt à faire une compétition, et ce qu'il te manque pour l'être. C'est gratuit.</p>
{cta_point}
<h2>Le coaching</h2>
<p><a href="/accompagnement/">Voir ce que comprend l'accompagnement</a></p>
<p>J'accompagne des pratiquants naturels, de la construction jusqu'à la scène : programme, diète, bilans vidéo, corrections d'exécution et posing. On commence toujours par un appel pour voir si ça colle.</p>
<p><a href="{app}/?source=site-accueil">Ouvrir l'app LF Coaching</a> · <a href="/a-propos/">Qui je suis</a></p>
""",
    },
    {
        "path": "/competitions-naturelles/",
        "nav": "Calendrier 2027",
        "calendar": True,
        "title": "Compétitions de bodybuilding naturel 2027 en Belgique et en France (calendrier)",
        "description": "Calendrier 2027 des compétitions de bodybuilding naturel en Belgique, en France et en Europe proche : WNBF, NCOBB, AFBBN, INBA. Dates confirmées par les fédérations, sources citées.",
        "h1": "Compétitions de bodybuilding naturel 2027 : Belgique, France et Europe proche",
        "lead": "Toutes les dates que j'ai pu relever pour 2027, show par show. « Confirmé » veut dire lu sur le site ou le compte officiel de la fédération. Le reste est marqué « à confirmer ».",
        "cta": "Quel show te correspond ? Fais le test",
        "body": """
<p class="note">Relevé du {releve} : {n_conf} dates confirmées sur {n_tot}. Beaucoup de fédérations publient leur calendrier en janvier, je mets la page à jour au fur et à mesure. Avant de t'inscrire, vérifie toujours sur le lien officiel.</p>
{calendar}
<h2>Comment choisir ton show</h2>
<ol>
<li><strong>La fédération d'abord.</strong> Regarde qui est testé, comment, et depuis combien de temps il faut être sans produit. Tout est sur la page <a href="/federations/">fédérations</a>.</li>
<li><strong>La date ensuite.</strong> Une sèche au naturel prend la plupart du temps 16 à 24 semaines. Compte à rebours depuis le show, et prévois large.</li>
<li><strong>La distance.</strong> Un show à 2 heures de route, c'est un hôtel en moins et une journée plus sereine.</li>
<li><strong>La catégorie.</strong> Vérifie que ta catégorie existe sur ce show, et s'il y a une classe débutants ou junior.</li>
</ol>
{cta_point}
""",
        "faq": [
            ("Quelles compétitions de bodybuilding naturel en Belgique en 2027 ?",
             "Dates confirmées au 28 novembre 2026 : Physique Mania Grand Prix (NCOBB) le 23 mai 2027 à Bredene, WNBF Belgium le 26 juin 2027 (nom et lieu pas encore annoncés), Belgian Championships NCOBB le 23 octobre 2027 à Bredene. Le championnat d'Europe NCOBB 2028 est prévu à Bredene du 30 juin au 2 juillet 2028."),
            ("Quelles compétitions de bodybuilding naturel en France en 2027 ?",
             "Calendrier prévisionnel AFBBN : Natural Show en mai 2027 (Le Perray-en-Yvelines, lieu à confirmer), Inter Natural Cup de Watten les 26 et 27 juin 2027, Natural Cup de Montady les 16 et 17 octobre 2027. L'INBA Grand Prix de France (1er et 2 octobre 2027) n'est pas encore confirmé par la fédération."),
            ("Quand sort le calendrier WNBF 2027 en Europe ?",
             "Fin novembre 2026, seuls WNBF Monaco (23 octobre 2027), WNBF Belgium (26 juin 2027) et le championnat d'Europe WNBF à Tarragone (septembre 2027, jour pas annoncé) étaient publiés. Les autres affiliés européens annoncent en général leurs dates en début d'année."),
            ("Combien de temps avant le show faut-il commencer la prépa ?",
             "Au naturel, la sèche dure la plupart du temps 16 à 24 semaines, plus si tu pars de loin. Et le posing se travaille bien avant, pas à 8 semaines du show."),
        ],
    },
    {
        "path": "/premiere-competition/",
        "nav": "Première compète",
        "title": "Ta première compétition de bodybuilding naturel : le guide (étapes, durée, budget)",
        "description": "Préparer sa première compétition de bodybuilding en naturel : choisir sa catégorie et sa fédération, durée de prépa, posing, budget réel (275 à 510 €), déroulé du jour J.",
        "h1": "Ta première compète en naturel : par où commencer",
        "lead": "Catégories, fédérations, tests, posing, durée d'une prépa : au début on n'y comprend rien, et c'est normal. Voilà l'ordre dans lequel je m'y prendrais.",
        "body": """
<nav class="toc"><a href="#categorie">1. Ta catégorie</a> <a href="#federation">2. Ta fédération</a> <a href="#date">3. Ta date</a> <a href="#prepa">4. Le déroulé d'une prépa</a> <a href="#posing">5. Le posing</a> <a href="#budget">6. Le budget</a> <a href="#jourj">7. Le jour J</a> <a href="#coach">8. Choisir un coach</a></nav>

<h2 id="categorie">1. Choisis ta catégorie</h2>
<p>Une catégorie, c'est un type de physique et une façon de le présenter. Les noms changent un peu d'une fédération à l'autre : lis toujours le règlement de la tienne.</p>
<ul>
<li><strong>Men's Physique</strong> : short de bain. On juge le haut du corps : épaules larges, taille fine, forme en V. Les jambes ne sont pas jugées. Peu de poses.</li>
<li><strong>Classic Physique</strong> : lignes, proportions et taille fine, tout le corps est jugé. Poses classiques, vacuum compris.</li>
<li><strong>Bodybuilding</strong> : le plus de masse, de densité et de condition. Toutes les poses imposées, plus une routine libre.</li>
<li><strong>Chez les femmes à la WNBF</strong>, de la moins à la plus musclée : Bikini, Figure, Fit Body, Women's Bodybuilding.</li>
<li><strong>Chez les femmes à la NPC</strong> : Fit Model, Bikini, Wellness (bas du corps plus développé), Figure, Women's Physique, Women's Bodybuilding.</li>
</ul>
<p>Attention aux faux amis : le Fit Body de la WNBF est très musclé, le Fit Model de la NPC est la catégorie la moins musclée. Et la WNBF n'a pas de Wellness.</p>
<p>Pour choisir : d'abord ton goût, ensuite ta ligne (le Classic va souvent aux physiques longilignes, le Bodybuilding aux plus compacts), puis ton niveau. Si ton bas du corps n'est pas encore au niveau, ce sera Men's Physique. Il existe aussi des classes junior, masters, débutants : elles te mettent face à des athlètes comparables.</p>

<h2 id="federation">2. Choisis ta fédération</h2>
<p>Toutes les fédérations dites naturelles ne testent pas de la même façon. C'est la première chose à regarder, avant la date et le lieu. Les 3 questions à poser : qui est testé (tout le monde ou seulement les vainqueurs), comment (polygraphe, urine, les deux), et depuis combien de temps il faut être sans produit.</p>
<p>Le détail par fédération est sur la page <a href="/federations/">fédérations naturelles</a>.</p>

<h2 id="date">3. Choisis ta date</h2>
<p>Prends un show du <a href="/competitions-naturelles/">calendrier</a>, puis compte à rebours. Au naturel, la sèche dure la plupart du temps 16 à 24 semaines. Plus long si tu pars de très loin. Prévois toujours plus large que trop court : arriver prêt en avance, c'est arriver serein.</p>

<h2 id="prepa">4. Le déroulé d'une prépa</h2>
<ol>
<li><strong>La construction.</strong> Tu prends du muscle, avec un programme, un carnet de séance et une alimentation suivie. Si tu veux concourir, tu es sérieux toute l'année.</li>
<li><strong>La sèche.</strong> 16 à 24 semaines la plupart du temps, avec des pauses de diète et des phases où on remonte les calories si besoin.</li>
<li><strong>Les dernières semaines.</strong> Idéalement tu es prêt en avance : tu remontes un peu les calories, tu évacues la fatigue.</li>
<li><strong>Le jour J.</strong> Pesée ou mesure, test antidopage, tan, passage devant les juges, puis les finales.</li>
<li><strong>L'après.</strong> On remonte progressivement. Cette phase se prépare autant que la sèche.</li>
</ol>
<p>Une prépa bien menée ne t'oblige pas à souffrir : tout s'adapte à ton emploi du temps. Le plan précis (calories, cardio, dernière semaine), c'est du cas par cas.</p>

<h2 id="posing">5. Le posing</h2>
<p>Sur scène, on ne juge pas ton physique, on juge ce que tu en montres. Le posing demande des mois : poses imposées, transitions, routine libre, tenir les poses sous la fatigue. Commence aujourd'hui, pas à 8 semaines du show. 10 minutes après chaque séance, filme-toi, fais-toi corriger.</p>

<h2 id="budget">6. Le budget réel</h2>
<div class="tablewrap"><table><thead><tr><th>Poste</th><th>Prix indicatif</th></tr></thead><tbody>
<tr><td>Licence de la fédération</td><td>50 à 100 €</td></tr>
<tr><td>Inscription au show</td><td>100 à 185 € par catégorie</td></tr>
<tr><td>Test antidopage (polygraphe)</td><td>45 à 75 €, souvent en liquide le jour J</td></tr>
<tr><td>Tan</td><td>80 à 150 €</td></tr>
<tr><td><strong>Total</strong></td><td><strong>275 à 510 €</strong>, environ 400 € en moyenne</td></tr>
</tbody></table></div>
<p>Ce qu'on oublie : une 2e catégorie, le trajet, l'hôtel, la tenue de scène.</p>

<h2 id="jourj">7. Le jour J</h2>
<p>En général : enregistrement, pesée ou mesure, test antidopage, tan, puis les préjugements (comparaisons) et les finales (routine, remise des prix). Les horaires changent d'un show à l'autre : lis le programme envoyé par l'organisateur et arrive tôt.</p>

<h2 id="coach">8. Choisir un coach</h2>
<p>Les questions à lui poser : a-t-il déjà concouru ou préparé des athlètes en fédération naturelle testée ? Comment se passe le suivi, et en combien de temps il répond ? Qui corrige ton posing ? Le plan s'adapte-t-il à ton emploi du temps et à ton matériel ? T'explique-t-il le pourquoi de chaque décision ? Que se passe-t-il après la scène ?</p>
<p>À fuir : une date ou un résultat promis sans avoir vu ton physique, un plan identique pour tout le monde, aucune question sur ta santé ou ton quotidien.</p>

<h2>Ta feuille de route en 3 minutes</h2>
<p>Dans l'app, tu réponds aux questions et tu repars avec ta catégorie probable, ta fédération, une échéance réaliste avec des shows aux dates vérifiées, et tes prochaines étapes.</p>
{cta_point}
""",
        "faq": [
            ("Combien de temps faut-il pour préparer une première compétition de bodybuilding naturel ?",
             "La sèche dure la plupart du temps 16 à 24 semaines au naturel, plus si tu pars de loin. Avant ça, il faut une phase de construction sérieuse, et le posing se travaille pendant des mois."),
            ("Combien coûte une compétition de bodybuilding ?",
             "Entre 275 et 510 €, environ 400 € en moyenne : licence (50 à 100 €), inscription (100 à 185 € par catégorie), test antidopage (45 à 75 €) et tan (80 à 150 €). Sans compter le trajet, l'hôtel ni la tenue."),
            ("Quelle catégorie choisir pour une première compète ?",
             "D'abord celle que tu as envie de présenter, ensuite celle qui va à ta ligne et à ton niveau. Si ton bas du corps n'est pas encore au niveau, le Men's Physique est souvent le bon départ. Cherche aussi une classe débutants ou junior."),
            ("Faut-il un coach pour sa première compétition ?",
             "Ce n'est pas obligatoire, mais une première prépa demande de décider vite sur les calories, la fatigue, le posing et la dernière semaine. Un regard extérieur évite beaucoup d'erreurs. Choisis quelqu'un qui connaît les fédérations naturelles testées."),
        ],
    },
    {
        "path": "/federations/",
        "nav": "Fédérations",
        "title": "Fédérations de bodybuilding naturel : WNBF, NPC Natural, AFBBN, NCOBB, INBA (comparatif)",
        "description": "Comparatif des fédérations de bodybuilding naturel actives en Belgique et en France : qui est testé, comment (polygraphe, urine), depuis combien de temps il faut être sans produit.",
        "h1": "Fédérations de bodybuilding naturel : laquelle choisir",
        "lead": "Une fédération « naturelle » n'est pas l'autre. Avant la date et le lieu, regarde comment elle teste. Voilà ce que j'ai pu vérifier, avec les sources.",
        "body": """
<div class="tablewrap"><table><thead><tr><th>Fédération</th><th>Où</th><th>Test</th><th>Ce qui est vérifié</th></tr></thead><tbody>
<tr><td><strong>WNBF</strong></td><td>Monde, affiliés en Belgique, Monaco, Pays-Bas, Royaume-Uni</td><td>Polygraphe avant chaque show, urine pour les vainqueurs de classe</td><td>10 ans sans stéroïdes ni testostérone exigés (<a href="https://wnbfaustralia.pages.dev/membership/drug-testing" rel="nofollow noopener">règles de test</a>)</td></tr>
<tr><td><strong>NPC Natural</strong></td><td>USA, NPC Worldwide en Europe (en France : APDF)</td><td>Show régional : urine des vainqueurs open OU polygraphe pour la moitié des athlètes ; Pro Qualifier : urine des vainqueurs ET polygraphe</td><td>3 ans sans stéroïdes, 6 mois sans diurétiques ni stimulants (<a href="https://npcnewsonline.com/npc-ifbb-pro-natural-contest-rules/" rel="nofollow noopener">règlement</a>)</td></tr>
<tr><td><strong>NCOBB</strong></td><td>Belgique (membre de Physique Mania)</td><td>Annonce travailler avec NADO Vlaanderen et des labos accrédités AMA</td><td>Fréquence et méthode pas précisées sur le site (<a href="https://ncobb.com/" rel="nofollow noopener">ncobb.com</a>)</td></tr>
<tr><td><strong>AFBBN</strong></td><td>France (membre de Physique Mania)</td><td>Se présente comme culturisme sans dopage</td><td>Méthode de test à lire dans leur règlement</td></tr>
<tr><td><strong>INBA / PNBA</strong></td><td>Monde, affiliés aux Pays-Bas et en France</td><td>Test antidopage compris dans l'inscription</td><td>Méthode exacte à lire (<a href="https://naturalbodybuilding.com/" rel="nofollow noopener">naturalbodybuilding.com</a>)</td></tr>
<tr><td><strong>BIFBB</strong></td><td>Belgique</td><td>Pas de test systématique connu à ce jour</td><td>Soumise à la loi belge antidopage ; renseigne-toi show par show</td></tr>
</tbody></table></div>
<h2>Les 3 questions à poser à n'importe quelle fédération</h2>
<ol><li>Qui est testé : tout le monde, ou seulement les vainqueurs ?</li><li>Comment : polygraphe, urine, les deux ?</li><li>Depuis combien de temps faut-il être sans produit ?</li></ol>
<h2>Et moi, je concours où ?</h2>
<p>À la WNBF, parce que chaque athlète passe au polygraphe et que les vainqueurs sont testés par urine. Les dates sont sur le <a href="/competitions-naturelles/">calendrier 2027</a>.</p>
{cta_point}
""",
        "faq": [
            ("Quelle est la fédération de bodybuilding naturel la plus stricte ?",
             "Parmi celles actives en Belgique et en France, la WNBF teste chaque athlète au polygraphe avant le show et les vainqueurs de classe par urine, avec 10 ans sans stéroïdes exigés. Pour les autres, regarde qui est testé, comment et depuis combien de temps."),
            ("Comment marche le test au polygraphe en bodybuilding naturel ?",
             "C'est un détecteur de mensonges : avant le show, l'athlète répond à des questions sur sa prise de produits. Selon la fédération, il est combiné à un test d'urine, souvent sur les vainqueurs."),
            ("Comment prendre une licence WNBF en Belgique ?",
             "La licence passe par l'affilié national, WNBF Belgium, qui annonce sa prochaine compétition le 26 juin 2027. Contacte-les par leur compte officiel, les inscriptions ouvrent en général en début d'année."),
            ("La NPC Natural est-elle vraiment naturelle ?",
             "Sur un show régional, soit les vainqueurs open sont testés par urine, soit la moitié des athlètes passe au polygraphe, avec 3 ans sans stéroïdes exigés. C'est un contrôle partiel : tout le monde n'est pas testé."),
        ],
    },
    {
        "path": "/bodybuilding-naturel/",
        "nav": "Le naturel",
        "title": "Bodybuilding naturel : définition, tests antidopage et ce qu'on peut viser",
        "description": "Ce qu'est le bodybuilding naturel : sans produits dopants, contrôlé par polygraphe et test d'urine selon la fédération. Ce que ça change pour la prépa et pour la scène.",
        "h1": "Le bodybuilding naturel, c'est quoi",
        "lead": "Du bodybuilding sans produits dopants, avec des fédérations qui le contrôlent. Ça change la façon de construire, de sécher et de monter sur scène.",
        "body": """
<h2>Naturel, ça veut dire quoi exactement</h2>
<p>Un athlète naturel ne prend ni stéroïdes, ni testostérone, ni SARMs, ni hormones, ni diurétiques pour la scène. Les fédérations naturelles fixent une durée minimale sans produit : 10 ans pour les stéroïdes à la WNBF, 3 ans à la NPC Natural.</p>
<h2>Comment c'est contrôlé</h2>
<ul>
<li><strong>Le polygraphe</strong> : avant le show, l'athlète répond à des questions sur sa prise de produits.</li>
<li><strong>Le test d'urine</strong> : envoyé à un laboratoire, souvent sur les vainqueurs de classe.</li>
<li><strong>Les deux</strong> : c'est ce que fait la WNBF.</li>
</ul>
<p>Le détail par fédération est sur la page <a href="/federations/">fédérations</a>.</p>
<h2>Ce que ça change pour toi</h2>
<ul>
<li>La construction est plus longue : on compte en années, pas en mois. La régularité fait la différence.</li>
<li>La sèche demande de la patience : la plupart du temps 16 à 24 semaines, pour garder un maximum de muscle.</li>
<li>Sur scène, tu es comparé à des athlètes dans la même situation que toi. C'est ça, l'intérêt.</li>
</ul>
<h2>Par où commencer</h2>
<p>Lis le <a href="/premiere-competition/">guide de la première compète</a>, regarde le <a href="/competitions-naturelles/">calendrier 2027</a>, puis fais le point dans l'app.</p>
{cta_point}
""",
        "faq": [
            ("Peut-on faire de la compétition de bodybuilding en étant naturel ?",
             "Oui. Des fédérations comme la WNBF, la NPC Natural, la NCOBB ou l'AFBBN organisent des compétitions réservées aux athlètes naturels, avec des contrôles (polygraphe, urine) qui varient selon la fédération."),
            ("Combien de temps faut-il être sans produit pour concourir en naturel ?",
             "Ça dépend de la fédération : 10 ans pour les stéroïdes et la testostérone à la WNBF, 3 ans à la NPC Natural (6 mois pour les diurétiques et stimulants)."),
        ],
    },
    {
        "path": "/test-pret-competition/",
        "nav": "Es-tu prêt ?",
        "title": "Es-tu prêt à faire ta première compétition ? Test gratuit bodybuilding naturel · LF Coaching",
        "description": "Test gratuit en 3 minutes : de pratiquant à athlète, es-tu prêt à faire une compétition de bodybuilding naturel ? Ton verdict, les points à régler et la marche à suivre.",
        "h1": "De pratiquant à athlète : es-tu prêt à faire ta compétition ?",
        "lead": "Une compétition, c'est un projet entier : la construction, la sèche, le jour J et l'après. Ce test te dit si tu es prêt à le suivre jusqu'au bout, et ce qu'il te manque si ce n'est pas encore le cas.",
        "body": """
<h2>Ce que le test regarde</h2>
<ul>
<li><strong>Ta base</strong> : ancienneté d'entraînement, masse musculaire, point de départ.</li>
<li><strong>Ton suivi</strong> : tes séances, tes calories et tes macros, tes pas.</li>
<li><strong>Ton analyse</strong> : voir tes progrès en chiffres, prendre du recul, ajuster.</li>
<li><strong>Ton projet et ton mental</strong> : pourquoi tu veux monter sur scène, comment tu vis un déficit.</li>
<li><strong>Ta façon de te faire aider</strong> : tout faire seul ou déléguer.</li>
<li><strong>Ton cadre de vie</strong> : travail, stress, déplacements, sommeil, blessures.</li>
<li><strong>Ton posing</strong> : le travailler souvent et connaître les poses de ta catégorie et de ta fédération.</li>
</ul>
<h2>Ce que tu obtiens</h2>
<ul>
<li>Un verdict : oui, oui mais, pas encore, ou une période de construction d'abord.</li>
<li>Ta catégorie, ta fédération et ton échéance réaliste, avec des shows aux dates vérifiées.</li>
<li>Un plan pour devenir athlète, pilier par pilier.</li>
<li>La possibilité de faire revoir ton objectif par moi, en DM.</li>
</ul>
<p>C'est gratuit et ça prend trois minutes. Tes réponses sur les produits dopants restent sur ton téléphone.</p>
<p><a class="btn" href="{app}/?source=site-test#scene">Faire le test</a></p>
<p class="note">Pour comprendre la suite, tu peux aussi lire <a href="/premiere-competition/">ta première compète</a> et <a href="/accompagnement/">ce que comprend l'accompagnement</a>.</p>
""",
        "faq": [
            ("Comment savoir si je suis prêt à faire ma première compétition de bodybuilding ?",
             "Il faut une base musculaire, un point de départ compatible avec la sèche, un suivi régulier de ton entraînement et de ton alimentation, un quotidien qui tient plusieurs mois, et une fédération naturelle ouverte. Le test gratuit évalue ces points."),
            ("Combien de temps dure une prépa au naturel ?",
             "La plupart du temps 16 à 24 semaines de sèche, plus si tu pars de loin."),
            ("Le test est-il gratuit ?",
             "Oui, il est gratuit et dure environ trois minutes."),
        ],
    },
    {
        "path": "/accompagnement/",
        "nav": "L'accompagnement",
        "title": "Coaching en ligne en bodybuilding naturel : l'accompagnement de Leni · LF Coaching",
        "description": "Ce que comprend l'accompagnement LF Coaching : programme, nutrition, bilans vidéo, posing, stratégie de compétition en naturel, pour qui c'est fait et comment ça se passe.",
        "h1": "L'accompagnement : de pratiquant à athlète",
        "lead": "Un suivi personnalisé pour préparer une première compétition de bodybuilding naturel, puis les suivantes. Voici ce que ça comprend, pour qui c'est fait et comment ça se passe.",
        "body": """
<h2>Ce que tu reçois</h2>
<ul>
<li><strong>Un programme d'entraînement et un plan nutritionnel à toi</strong>, adaptés à ton emploi du temps, à ton matériel et à ta progression.</li>
<li><strong>Un bilan chaque semaine.</strong> Je lis tes données et tes photos, et je te réponds en vidéo.</li>
<li><strong>Des corrections d'exécution en vidéo.</strong> Tu filmes une série par exercice, je te dis quoi ajuster.</li>
<li><strong>Le posing.</strong> Tu le travailles chaque jour, je le corrige en vidéo, et pendant la prépa tu peux réserver un appel posing par semaine.</li>
<li><strong>Ta stratégie de compétition</strong> : la catégorie, la fédération, la date et le show, puis la préparation jusqu'au jour J.</li>
<li><strong>Des échanges sur WhatsApp</strong> et des appels quand c'est utile.</li>
<li><strong>L'accès à la LF Athlete Academy</strong> et à l'app de suivi.</li>
</ul>
<h2>Comment ça se passe</h2>
<ol>
<li><strong>Tu fais le test.</strong> En trois minutes, tu vois si tu es prêt à faire une compétition et ce qu'il te manque.</li>
<li><strong>On fait un appel découverte.</strong> On regarde ton niveau, ton objectif et ce qu'il faudrait pour y arriver. Si je ne suis pas la bonne personne pour t'aider, je te le dis.</li>
<li><strong>On fixe la timeline.</strong> L'objectif est confirmé ensemble, avec la date de départ et les grandes étapes.</li>
<li><strong>On avance par blocs de 6 mois.</strong> La construction, la sèche, le jour J et l'après : la phase de récupération et le débrief. On continue ensuite si tu le souhaites.</li>
</ol>
<h2>Pour qui c'est fait</h2>
<ul>
<li>Tu t'entraînes sérieusement depuis un moment et tu veux monter sur scène en naturel.</li>
<li>Tu es prêt à suivre ton entraînement, ton alimentation et tes pas, et à ajuster avec moi.</li>
<li>Tu acceptes de te faire accompagner plutôt que de tout faire seul.</li>
</ul>
<h2>Pour qui ce n'est pas fait</h2>
<ul>
<li>Tu prends des produits dopants : je coache uniquement au naturel.</li>
<li>Tu cherches un plan identique pour tout le monde ou une promesse de résultat sans m'avoir montré ton physique.</li>
<li>Tu as moins de 18 ans : c'est possible, avec la validation d'un parent.</li>
</ul>
<h2>Ma façon de travailler</h2>
<p>Je t'explique le pourquoi de chaque décision. Le niveau de sacrifice se discute, dans les limites de ta santé. Pas de fausse urgence : si ce n'est pas le bon moment, je te dis ce qu'il faut faire d'abord.</p>
<p>Le prix, je le donne en appel, une fois que je sais ce dont tu as besoin.</p>
<h2>Par où commencer</h2>
<p><a class="btn" href="{app}/?source=site-accompagnement#scene">Faire le test : es-tu prêt ?</a></p>
<p>Tu préfères m'écrire ? <a href="https://ig.me/m/leni_fit_">Envoie-moi un message sur Instagram</a>, avec le mot ANALYSE si tu veux un avis sur ton physique.</p>
""",
        "faq": [
            ("Qu'est-ce que comprend l'accompagnement LF Coaching ?",
             "Un programme et un plan nutritionnel personnalisés, un bilan vidéo chaque semaine, des corrections d'exécution et de posing en vidéo, la stratégie de compétition (catégorie, fédération, date) et des échanges sur WhatsApp."),
            ("Faut-il avoir déjà fait une compétition ?",
             "Non. L'accompagnement est pensé pour préparer une première compétition de bodybuilding naturel, puis les suivantes. Le test gratuit te dit si tu es prêt et ce qu'il te manque."),
            ("Combien coûte l'accompagnement ?",
             "Le prix est donné en appel découverte, après avoir regardé ton niveau et ton objectif."),
            ("Accompagnes-tu des personnes qui prennent des produits dopants ?",
             "Non, uniquement au naturel."),
        ],
    },
    {
        "path": "/a-propos/",
        "nav": "Qui je suis",
        "title": "Leni Fauconnier, athlète et coach en bodybuilding naturel · LF Coaching",
        "description": "Leni Fauconnier, coach en ligne et athlète en bodybuilding naturel : WNBF Belgium 2024, Cornetto Cup 2025 (BIFBB), formé EREPS niveau 4 et NASM.",
        "h1": "Leni Fauconnier, athlète naturel et coach",
        "lead": "J'ai 21 ans, je concours en naturel et j'accompagne des pratiquants qui veulent progresser ou monter sur scène, en Belgique, en France et ailleurs.",
        "body": """
<figure class="portrait"><img src="/assets/leni-profil.jpg" alt="Leni Fauconnier sur scène" width="480" loading="lazy"></figure>
<h2>Mon parcours en compétition</h2>
<ul>
<li>4e en Junior Bodybuilding, WNBF Belgium 2024.</li>
<li>1er en Men's Physique Junior, Cornetto Cup 2025 (BIFBB).</li>
<li>3e en Men's Physique Open, Cornetto Cup 2025 (BIFBB).</li>
</ul>
<p>La saison 2027 est en préparation. J'ai aussi suivi pas mal de shows de près, parfois en backstage : NPC, NPC Natural, IFBB, IFBB Pro League, WNBF.</p>
<h2>Ma formation</h2>
<ul><li>EREPS niveau 4.</li><li>NASM.</li></ul>
<h2>Comment je coache</h2>
<p>Programme et diète adaptés à ton emploi du temps et à ton matériel, bilans vidéo, corrections d'exécution, posing, et une app pour tout suivre. Je t'explique le pourquoi de chaque décision. On commence par un appel pour voir si ça colle.</p>
<p><a class="btn" href="{app}/?source=site-a-propos">Ouvrir l'app et réserver un appel</a></p>
<p>Instagram : <a href="https://www.instagram.com/leni_fit_/">@leni_fit_</a></p>
""",
    },
]
