# Textes des pages du site thelfmethod.com.
# Façon de parler de Leni : tutoiement, phrases courtes, pas de ton pub, pas de tiret cadratin.
# Les champs body sont formatés par build.py : {calendar}, {releve}, {n_conf}, {n_tot}, {cta_test}, {app},
# {filles} (cartes des pages filles). Les pages de la phase 2 sont dans pages_phase2.py.
# Ne jamais mettre d'accolade littérale dans un body.
# "menu": libellé dans le menu (4 entrées au plus : au-delà il faut les cacher). Les autres pages vont dans le pied.
# Le gratuit dit quoi viser et quand ; le comment (plan de prépa, calories, peak week) reste dans le coaching.

PAGES = [
    {
        "path": "/",
        "updated": "2026-12-26",
        "nav": "Accueil",
        "title": "Coach bodybuilding naturel en ligne · LF Coaching",
        "description": "Coaching en ligne en bodybuilding naturel avec Leni Fauconnier : calendrier des compétitions naturelles en France et en Belgique, guide de la première compète, fédérations.",
        "h1": "Bodybuilding naturel : prépare ta première scène",
        "lead": "Je suis Leni, athlète naturel en compétition et coach. Ici tu trouves ce que j'aurais voulu avoir avant ma première compète : les dates, les fédérations, les étapes.",
        "pleine": True,
    },
    {
        "path": "/premiere-competition/",
        "menu": "Première compète", "icone": "podium",
        "updated": "2026-12-25",
        "nav": "Première compète",
        "title": "Ta première compétition de bodybuilding naturel : le guide",
        "description": "Préparer sa première compétition de bodybuilding en naturel : choisir sa catégorie et sa fédération, durée de prépa, posing, budget réel (275 à 535 €), déroulé du jour J.",
        "h1": "Ta première compète en naturel : par où commencer",
        "lead": "Catégories, fédérations, tests, posing, durée d'une prépa : au début on n'y comprend rien, et c'est normal. Voilà l'ordre dans lequel je m'y prendrais.",
        "pleine": True,
        "faq": [
            ("Je peux faire deux catégories le même jour ?",
             "Souvent oui, si tu rentres dans les critères des deux. Par exemple Classic Physique et Bodybuilding. Tu paies une inscription en plus, et tu travailles deux séries de poses. Pour une première, une seule suffit largement."),
            ("Je peux travailler ou étudier pendant ma prépa ?",
             "Oui, la plupart des athlètes naturels le font. Regarde quand même tes grosses périodes, comme les examens ou un déménagement, avant de choisir ta date."),
            ("Je peux y aller seul ?",
             "Oui, mais c'est plus confortable à deux : quelqu'un gère le sac, les horaires et le téléphone. S'il vient en coulisses, il lui faut souvent un pass payant."),
            ("Faut-il un coach pour sa première compétition ?",
             "Ce n'est pas obligatoire, mais une première prépa demande de décider vite sur les calories, la fatigue, le posing et la dernière semaine. Un regard extérieur évite beaucoup d'erreurs. Choisis quelqu'un qui connaît les fédérations naturelles testées."),
        ],
    },
    {
        "path": "/competitions-naturelles/",
        "menu": "Calendrier", "icone": "date",
        "updated": "2026-12-22",
        "nav": "Calendrier 2027",
        "calendar": True,
        "title": "Compétitions de bodybuilding naturel 2027 : Belgique et France",
        "description": "Calendrier 2027 des compétitions de bodybuilding naturel en Belgique, en France et en Europe proche : WNBF, NPC, NCOBB, AFBBN, INBA. Dates confirmées par les fédérations, sources citées.",
        "h1": "Compétitions de bodybuilding naturel 2027 : Belgique, France et Europe proche",
        "lead": "Toutes les dates que j'ai pu relever pour 2027, show par show. « Confirmé » veut dire lu sur le site ou le compte officiel de la fédération. Le reste est marqué « à confirmer ».",
        "cta": "Quel show te correspond ? Fais le test",
        "body": """
<p class="note">Relevé du {releve} : {n_conf} dates confirmées sur {n_tot}. Beaucoup de fédérations publient leur calendrier en janvier, je mets la page à jour au fur et à mesure. Avant de t'inscrire, vérifie toujours sur le lien officiel.</p>
{calendar}
<h2>Comment choisir ton show</h2>
<ol>
<li><strong>La fédération d'abord.</strong> Regarde qui est testé, comment, et depuis combien de temps il faut être sans produit. Tout est sur la page <a href="/federations/">fédérations</a>.</li>
<li><strong>Ton pays.</strong> À la WNBF et à la NPC Worldwide, ton pays peut te demander de concourir d'abord chez lui avant d'aller ailleurs. Regarde sa règle sur la page de ta <a href="/federations/">fédération</a>.</li>
<li><strong>La date ensuite.</strong> Une sèche au naturel prend 16 à 30 semaines selon ton point de départ. Compte à rebours depuis le show, et prévois large.</li>
<li><strong>La distance.</strong> Un show à 2 heures de route, c'est un hôtel en moins et une journée plus sereine.</li>
<li><strong>La catégorie.</strong> Vérifie que ta catégorie existe sur ce show, et s'il y a une classe débutants ou junior.</li>
</ol>
{cta_test}
""",
        "faq": [
            ("Quelles compétitions de bodybuilding naturel en Belgique en 2027 ?",
             "Dates confirmées au 22 décembre 2026 : Physique Mania Grand Prix (NCOBB) le 23 mai 2027 à Bredene, WNBF Lion Cup le 26 juin 2027 au Wolubilis à Bruxelles, régional naturel NPC Worldwide le 19 septembre 2027 à Anvers, Belgian Championships NCOBB le 23 octobre 2027 à Bredene. Le championnat d'Europe NCOBB 2028 est prévu à Bredene du 30 juin au 2 juillet 2028."),
            ("Quelles compétitions de bodybuilding naturel en France en 2027 ?",
             "À la WNBF, la Heroes Cup Pro les 25 et 26 septembre 2027 à Montargis. À l'AFBBN (calendrier prévisionnel) : Natural Show en mai 2027 (Le Perray-en-Yvelines, lieu à confirmer), Inter Natural Cup de Watten les 26 et 27 juin 2027, Natural Cup de Montady les 16 et 17 octobre 2027. L'INBA Grand Prix de France (1er et 2 octobre 2027) n'est pas encore confirmé par la fédération."),
            ("Quand sort le calendrier WNBF 2027 en Europe ?",
             "Une partie est déjà sortie. Au 22 décembre 2026 : Pays-Bas (18 avril et 18 septembre 2027), Royaume-Uni (6 juin, 9 et 10 octobre), Belgique (26 juin), France (25 et 26 septembre), Irlande (26 septembre), Monaco (23 octobre) et le championnat d'Europe à Tarragone (septembre, jour pas annoncé). Les autres pays n'ont rien publié."),
            ("Combien de temps avant le show faut-il commencer la prépa ?",
             "Au naturel, compte 16 à 30 semaines de sèche selon ton taux de gras de départ et ton expérience. Et le posing se travaille bien avant, pas à 8 semaines du show."),
        ],
    },
    {
        "path": "/federations/",
        "menu": "Fédérations", "icone": "ecu",
        "updated": "2026-12-22",
        "nav": "Fédérations",
        "title": "Fédérations de bodybuilding naturel : WNBF, NPC, AFBBN, NCOBB",
        "description": "Comparatif des fédérations de bodybuilding naturel actives en Belgique et en France : qui est testé, comment (polygraphe, urine), depuis combien de temps il faut être sans produit.",
        "h1": "Fédérations de bodybuilding naturel : laquelle choisir",
        "lead": "Une fédération « naturelle » n'est pas l'autre. Avant la date et le lieu, regarde comment elle teste. Voilà ce que j'ai pu vérifier, avec les sources.",
        "body": """
<div class="tablewrap"><table><thead><tr><th>Fédération</th><th>Où</th><th>Test</th><th>Ce qui est vérifié</th></tr></thead><tbody>
<tr><td><strong>WNBF</strong></td><td>Monde, affiliés en Belgique, France, Pays-Bas, Royaume-Uni, Irlande, Monaco</td><td>France : polygraphe pour tous, urine pour le top 3 pro et les cartes pro. Belgique : urine, polygraphe ou les deux</td><td>10 ans sans stéroïdes ni testostérone (<a href="https://wnbf.fr/en/anti-dopage" rel="nofollow noopener">WNBF France</a>, <a href="https://wnbf.be/" rel="nofollow noopener">WNBF Belgium</a>)</td></tr>
<tr><td><strong>NPC Natural</strong></td><td>États-Unis, et NPC Worldwide en Europe</td><td>En Europe : urine ou sang, au moins le vainqueur overall de chaque division open en régional, le top 2 en Pro Qualifier. Jamais le polygraphe seul</td><td>3 ans sans stéroïdes (<a href="https://www.ifbbpro.com/npc-worldwide/natural-contest-rules/" rel="nofollow noopener">règlement NPC Worldwide</a>)</td></tr>
<tr><td><strong>NCOBB</strong></td><td>Belgique (membre de Physique Mania)</td><td>Contrôles par les autorités officielles, avant, pendant ou après, analysés par des labos accrédités AMA</td><td>Nombre de tests et délai sans produit pas précisés (<a href="https://ncobb.com/terms-and-conditions" rel="nofollow noopener">conditions NCOBB</a>)</td></tr>
<tr><td><strong>AFBBN</strong></td><td>France (membre de Physique Mania)</td><td>Amateurs : contrôle en cas de doute légitime, à leur charge. Pros : contrôle obligatoire</td><td>Refus ou test positif : radiation à vie. Pas de délai sans produit écrit (<a href="https://afbbn.fr/ethique_afbbn_lutte_dopage/" rel="nofollow noopener">règlement</a>)</td></tr>
<tr><td><strong>INBA / PNBA</strong></td><td>Monde, affiliés aux Pays-Bas et en France</td><td>Urine ou sang, contrôles aléatoires. Pas de polygraphe</td><td>Suit la liste de l'AMA, sanctions d'1 an à vie (<a href="https://naturalbodybuilding.com/banned-substances/" rel="nofollow noopener">naturalbodybuilding.com</a>)</td></tr>
<tr><td><strong>BIFBB</strong></td><td>Belgique</td><td>Pas de test systématique connu à ce jour</td><td>Soumise à la loi belge antidopage ; renseigne-toi show par show</td></tr>
</tbody></table></div>
<h2>La page de chaque fédération</h2>
<p>Dates, inscription, tests, catégories : le détail, avec les sources.</p>
{filles}
<h2>Les 3 questions à poser à n'importe quelle fédération</h2>
<ol><li>Qui est testé : tout le monde, ou seulement les vainqueurs ?</li><li>Comment : polygraphe, urine, les deux ?</li><li>Depuis combien de temps faut-il être sans produit ?</li></ol>
<h2>Et moi, je concours où ?</h2>
<p>À la WNBF, parce qu'elle contrôle par polygraphe et par urine, et que les délais sans produit sont les plus longs que j'ai trouvés. Les dates sont sur le <a href="/competitions-naturelles/">calendrier 2027</a>.</p>
{cta_test}
""",
        "faq": [
            ("Quelle est la fédération de bodybuilding naturel la plus stricte ?",
             "Parmi celles actives en Belgique et en France, c'est la WNBF qui demande le plus long délai : 10 ans sans stéroïdes. En France, chaque athlète passe au polygraphe, avec un test d'urine pour le top 3 pro et les cartes pro. En Belgique, les contrôles se font par urine, par polygraphe ou les deux. Pour les autres, regarde qui est testé, comment et depuis combien de temps."),
            ("Comment marche le test au polygraphe en bodybuilding naturel ?",
             "C'est un détecteur de mensonges : avant le show, l'athlète répond à des questions sur sa prise de produits. À la WNBF France, il reste valable 6 semaines. Selon la fédération, il est combiné à un test d'urine, souvent pour les premiers."),
            ("Comment prendre une licence WNBF en Belgique ?",
             "Sur le site wnbf.be. Elle coûte 69 €, pour les citoyens belges et les résidents en Belgique. Les inscriptions à la Lion Cup du 26 juin 2027 sont ouvertes."),
            ("La NPC Natural est-elle vraiment naturelle ?",
             "Elle contrôle, mais pas tout le monde. En Europe, la NPC Worldwide teste par urine ou par sang au moins le vainqueur overall de chaque division open sur un régional, et le top 2 sur un Pro Qualifier, avec 3 ans sans stéroïdes exigés."),
        ],
    },
    {
        "path": "/bodybuilding-naturel/",
        "updated": "2026-12-22",
        "nav": "Le naturel",
        "title": "Bodybuilding naturel : définition, tests et ce qu'on peut viser",
        "description": "Ce qu'est le bodybuilding naturel : sans produits dopants, contrôlé par polygraphe et test d'urine selon la fédération. Ce que ça change pour la prépa et pour la scène.",
        "h1": "Le bodybuilding naturel, c'est quoi",
        "lead": "Du bodybuilding sans produits dopants, avec des fédérations qui le contrôlent. Ça change la façon de construire, de sécher et de monter sur scène.",
        "body": """
<h2>Naturel, ça veut dire quoi exactement</h2>
<p>Un athlète naturel ne prend ni stéroïdes, ni testostérone, ni SARMs, ni hormones, ni diurétiques pour la scène. Les fédérations naturelles fixent une durée minimale sans produit : 10 ans pour les stéroïdes à la WNBF, 3 ans à la NPC Natural.</p>
<h2>Comment c'est contrôlé</h2>
<ul>
<li><strong>Le polygraphe</strong> : avant le show, l'athlète répond à des questions sur sa prise de produits.</li>
<li><strong>Le test d'urine</strong> : envoyé à un laboratoire, souvent pour les premiers de chaque catégorie.</li>
<li><strong>Les deux</strong> : c'est ce que fait la WNBF France, selon le résultat de l'athlète.</li>
</ul>
<p>Le détail par fédération est sur la page <a href="/federations/">fédérations</a>.</p>
<h2>Ce que ça change pour toi</h2>
<ul>
<li>La construction est plus longue : on compte en années, pas en mois. La régularité fait la différence.</li>
<li>La sèche demande de la patience : 16 à 30 semaines selon ton point de départ, pour garder un maximum de muscle.</li>
<li>Sur scène, tu es comparé à des athlètes dans la même situation que toi. C'est ça, l'intérêt.</li>
</ul>
<h2>Par où commencer</h2>
<p>Lis le <a href="/premiere-competition/">guide de la première compète</a>, regarde le <a href="/competitions-naturelles/">calendrier 2027</a>, puis fais le point dans l'app.</p>
{cta_test}
""",
        "faq": [
            ("Peut-on faire de la compétition de bodybuilding en étant naturel ?",
             "Oui. Des fédérations comme la WNBF, la NPC Natural, la NCOBB ou l'AFBBN organisent des compétitions réservées aux athlètes naturels, avec des contrôles (polygraphe, urine) qui varient selon la fédération."),
            ("Combien de temps faut-il être sans produit pour concourir en naturel ?",
             "Ça dépend de la fédération : 10 ans pour les stéroïdes et la testostérone à la WNBF, 3 ans à la NPC Natural. D'autres fédérations n'écrivent aucun délai : demande-leur."),
        ],
    },
    {
        "path": "/test-pret-competition/",
        "updated": "2026-12-22",
        "nav": "Es-tu prêt ?",
        "title": "Es-tu prêt pour ta première compétition ? Le test gratuit",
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
<p>C'est gratuit et ça prend trois minutes. Pour voir ton résultat, tu me laisses ton prénom et un moyen de te répondre : Instagram, WhatsApp ou e-mail. Tes réponses sur les produits dopants restent sur ton téléphone.</p>
""",
        "faq": [
            ("Comment savoir si je suis prêt à faire ma première compétition de bodybuilding ?",
             "Il faut une base musculaire, un point de départ compatible avec la sèche, un suivi régulier de ton entraînement et de ton alimentation, un quotidien qui tient plusieurs mois, et une fédération naturelle ouverte. Le test gratuit évalue ces points."),
            ("Combien de temps dure une prépa au naturel ?",
             "Compte 16 à 30 semaines de sèche, selon ton taux de gras de départ et ton expérience."),
            ("Le test est-il gratuit ?",
             "Oui, il est gratuit et dure environ trois minutes."),
        ],
    },
    {
        "path": "/accompagnement/",
        "menu": "Coaching", "icone": "bulle",
        "updated": "2026-12-26",
        "nav": "L'accompagnement",
        "title": "Coaching en ligne en bodybuilding naturel : l'accompagnement",
        "description": "Ce que comprend l'accompagnement LF Coaching : programme, nutrition, bilans vidéo, posing, stratégie de compétition en naturel, pour qui c'est fait et comment ça se passe.",
        "h1": "L'accompagnement : de pratiquant à athlète",
        "lead": "Un suivi personnalisé pour préparer une première compétition de bodybuilding naturel, puis les suivantes. Voici ce que ça comprend, pour qui c'est fait et comment ça se passe.",
        "body": """
<h2>Ce que tu reçois</h2>
<ul>
<li><strong>Un programme d'entraînement et un plan nutritionnel à toi</strong>, adaptés à ton emploi du temps, à ton matériel et à ta progression.</li>
<li><strong>Un bilan chaque semaine.</strong> Je lis tes données et tes photos, et je te réponds en vidéo.</li>
<li><strong>Des corrections d'exécution en vidéo.</strong> Tu filmes une série par exercice, je te dis quoi ajuster.</li>
<li><strong>Le posing.</strong> Tu le travailles chaque jour et je le corrige en vidéo.</li>
<li><strong>Un appel posing par semaine pendant ta prépa.</strong> On fait tes poses en direct, et tu me dis comment tu vis la sèche.</li>
<li><strong>Ta stratégie de compétition</strong> : la catégorie, la fédération, la date et le show, puis la préparation jusqu'au jour J.</li>
<li><strong>Moi, sur WhatsApp.</strong> Je te réponds sous 24 h en semaine. Pendant ta prépa, tu peux m'écrire tous les jours, dimanche compris.</li>
<li><strong>Ton app.</strong> Tes séances, ta diète, tes bilans, tes vidéos corrigées et ta timeline jusqu'au show, au même endroit. Je la développe pour mes élèves, elle leur est réservée.</li>
<li><strong>La formation LF Athlete Academy</strong>, pour comprendre ce que tu fais et pourquoi.</li>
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
             "Un programme et un plan nutritionnel personnalisés, un bilan vidéo chaque semaine, des corrections d'exécution et de posing en vidéo, un appel posing par semaine pendant la prépa, une app réservée aux élèves, la stratégie de compétition (catégorie, fédération, date) et des échanges sur WhatsApp."),
            ("Faut-il avoir déjà fait une compétition ?",
             "Non. L'accompagnement est pensé pour préparer une première compétition de bodybuilding naturel, puis les suivantes. Le test gratuit te dit si tu es prêt et ce qu'il te manque."),
            ("Combien coûte l'accompagnement ?",
             "Le prix est donné en appel découverte, après avoir regardé ton niveau et ton objectif."),
            ("Accompagnes-tu des personnes qui prennent des produits dopants ?",
             "Non, uniquement au naturel."),
            ("J'ai moins de 18 ans, c'est possible ?",
             "Oui, avec la validation d'un parent."),
        ],
    },
    {
        "path": "/a-propos/",
        "updated": "2026-12-22",
        "nav": "Qui je suis",
        "title": "Leni Fauconnier, athlète et coach en bodybuilding naturel",
        "description": "Leni Fauconnier, coach en ligne et athlète en bodybuilding naturel : WNBF Belgium 2024, Cornetto Cup 2025 (BIFBB), formé EREPS niveau 4 et NASM.",
        "h1": "Leni Fauconnier, athlète naturel et coach",
        "lead": "J'ai 21 ans, je concours en naturel et j'accompagne des pratiquants qui veulent progresser ou monter sur scène, en Belgique, en France et ailleurs.",
        "body": """
<h2>Mon parcours en compétition</h2>
<ul>
<li>4e en Junior Bodybuilding, WNBF Belgium 2024.</li>
<li>1er en Men's Physique Junior, Cornetto Cup 2025 (BIFBB).</li>
<li>1er en New Face, Men's Physique, Cornetto Cup 2025 (BIFBB).</li>
<li>3e en Men's Physique Open, Cornetto Cup 2025 (BIFBB).</li>
</ul>
<p>La saison 2027 est en préparation. J'ai aussi suivi pas mal de shows de près, parfois en backstage : NPC, NPC Natural, IFBB, IFBB Pro League, WNBF.</p>
<h2>Ma formation</h2>
<ul><li>EREPS niveau 4.</li><li>NASM.</li></ul>
<h2>Comment je coache</h2>
<p>Programme et diète adaptés à ton emploi du temps et à ton matériel, bilans vidéo, corrections d'exécution, posing, et une app pour tout suivre. Je t'explique le pourquoi de chaque décision. On commence par un appel pour voir si ça colle.</p>
<p>Instagram : <a href="https://www.instagram.com/leni_fit_/">@leni_fit_</a></p>
""",
    },
    {
        "path": "/mentions-legales/",
        "updated": "2026-12-22",
        "nav": "Mentions légales",
        "hors_menu": True,
        "title": "Mentions légales et confidentialité · LF Coaching",
        "description": "Qui édite thelfmethod.com, comment me contacter, qui héberge le site et ce qui se passe avec tes données.",
        "h1": "Mentions légales et confidentialité",
        "lead": "Qui est derrière ce site, comment me joindre et ce qui se passe avec tes données.",
        "body": """
<h2>Qui édite ce site</h2>
<p>Leni Fauconnier, entreprise individuelle, sous le nom LF Coaching.<br>
Rue de Mons-Lez-Liège 316, 4400 Flémalle, Belgique.<br>
Numéro d'entreprise (BCE) : 1033.759.781. Numéro de TVA : BE 1033.759.781.<br>
E-mail : <a href="mailto:leni@thelfmethod.com">leni@thelfmethod.com</a></p>
<h2>Qui l'héberge</h2>
<p>GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis (service GitHub Pages).</p>
<h2>Tes données sur ce site</h2>
<p>Ce site n'a ni formulaire, ni compte, ni cookie. Les listes que tu coches restent sur ton appareil.</p>
<p>Pour savoir quelles pages servent, je compte les pages vues, le site d'où vient la visite (Google ou Instagram par exemple), jusqu'où la page est lue et les clics sur les boutons. Aucun identifiant n'est créé et je ne vois pas qui tu es. Ces chiffres sont gardés chez Supabase, à Francfort. Les hébergeurs (GitHub et Supabase) reçoivent l'adresse IP des visiteurs pour faire marcher le site et le protéger.</p>
<p>Quand tu cliques vers l'app, l'adresse contient le nom de la page d'où tu viens (par exemple « site-accueil »). Ça me dit quelle page est utile, pas qui tu es. Dans l'app et pendant le test, c'est la <a href="{app}/confidentialite.html">politique de confidentialité de LF Coaching</a> qui s'applique : ce que je garde, combien de temps et comment demander l'effacement. Instagram et les sites des fédérations ont leurs propres règles.</p>
<h2>Ce que valent les informations</h2>
<p>Les dates, les prix et les règlements viennent des fédérations et peuvent changer. Celui qui fait foi, c'est toujours leur site. Les pages donnent des repères généraux, elles ne remplacent pas l'avis d'un médecin.</p>
<h2>Textes et photos</h2>
<p>Les textes et les photos de ce site sont à LF Coaching. Tu peux citer un passage avec un lien vers la page. Les noms des fédérations et des compétitions appartiennent à leurs propriétaires.</p>
""",
    },
]

from pages_phase2 import PAGES as _PHASE2  # noqa: E402

PAGES += _PHASE2

from pages_vitrine import CORPS as _CORPS  # noqa: E402

for _p in PAGES:
    if _p["path"] in _CORPS:
        _p["body"] = _CORPS[_p["path"]]

from pages_design import applique as _applique  # noqa: E402

_applique(PAGES)
