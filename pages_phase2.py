# Phase 2 : une page par fédération et une page par étape de la première compète.
# Mêmes règles que pages.py (textes de Leni, pas d'accolade littérale dans un body).
# "parent" : page pilier. La page n'est pas dans le menu du haut ; build.py ajoute le fil d'Ariane,
# les cartes sur la page pilier (champ filles) et le bloc « À lire aussi ».
# "carte" : phrase de la carte sur la page pilier. "feds" : fédérations affichées par le champ shows.
# "sources" : liste (texte, lien), affichée en bas avec la date de lecture "lu_le".

LU = "2026-12-22"

PAGES = [
    # ---------------------------------------------------------------- fédérations
    {
        "path": "/federations/wnbf/",
        "parent": "/federations/",
        "nav": "WNBF",
        "carte": "Polygraphe et urine, 10 ans sans stéroïdes, un affilié par pays.",
        "updated": "2026-12-26", "lu_le": LU, "lu": "Lues entre le 22 et le 26 décembre 2026.",
        "feds": ["wnbf", "wnbf-belgium", "wnbf-france", "wnbf-netherlands", "wnbf-uk", "wnbf-ireland", "wnbf-europe"],
        "title": "WNBF en Belgique et en France : licence, tests, dates 2027",
        "description": "Concourir à la WNBF : licence, inscription, polygraphe, test d'urine, catégories, carte pro et dates 2027 (Lion Cup à Bruxelles, Heroes Cup à Montargis).",
        "h1": "WNBF : comment y concourir en Belgique et en France",
        "lead": "La WNBF est une fédération mondiale de bodybuilding naturel, avec un affilié par pays. C'est celle où je concours. Voilà ce qu'il faut savoir avant de t'inscrire.",
        "cta": "Vois si tu es prêt pour ce show",
        "body": """
<h2>Quelles sont les prochaines dates ?</h2>
<p>En Belgique, la Lion Cup le 26 juin 2027 à Bruxelles. En France, la Heroes Cup Pro les 25 et 26 septembre 2027 à Montargis.</p>
{shows}
<h2>Qui est testé, et comment ?</h2>
<p>Par polygraphe et par urine. Qui passe quoi dépend du pays :</p>
<ul>
<li><strong>En France</strong> : polygraphe obligatoire pour tous, avant le show et sur rendez-vous. Il reste valable 6 semaines : pour la Heroes Cup 2027, il doit dater du 14 août ou après. En plus, test d'urine pour le top 3 pro et pour ceux qui gagnent une carte pro. Des contrôles surprises sont possibles hors saison.</li>
<li><strong>En Belgique</strong> : contrôles par urine, par polygraphe ou les deux, le jour du show et en dehors, avec l'ONAD de Bruxelles et le laboratoire de Gand, accrédité par l'Agence mondiale antidopage. Tous les athlètes paient une participation aux frais, mais le site ne dit pas si tout le monde est testé.</li>
</ul>
<h2>Depuis combien de temps faut-il être sans produit ?</h2>
<p>10 ans pour les stéroïdes, la testostérone, l'hormone de croissance et les peptides. Les autres délais publiés par la WNBF France :</p>
<div class="tablewrap petit"><table><thead><tr><th>Produit</th><th>Délai</th></tr></thead><tbody>
<tr><td>Stéroïdes, testostérone, hormone de croissance, peptides</td><td>10 ans</td></tr>
<tr><td>SARM, SERM</td><td>5 ans</td></tr>
<tr><td>Prohormones, DHEA, clenbutérol</td><td>2 ans</td></tr>
<tr><td>GLP-1 sans ordonnance</td><td>1 an (dès le 1er janvier 2027)</td></tr>
<tr><td>Diurétiques sur ordonnance</td><td>3 mois</td></tr>
</tbody></table></div>
<p>Si tu prends un médicament, écris à ta fédération avant de t'inscrire. Ne devine pas.</p>
<h2>Combien ça coûte ?</h2>
<div class="tablewrap petit"><table><thead><tr><th>Poste</th><th>Lion Cup (Belgique)</th><th>Heroes Cup (France)</th></tr></thead><tbody>
<tr><td>Licence</td><td>69 €</td><td>69 € par année civile</td></tr>
<tr><td>Inscription amateur, 1 catégorie</td><td>129 € membre, 169 € non-membre</td><td>119 €</td></tr>
<tr><td>Catégorie en plus</td><td>70 € (199 € les deux, membre)</td><td>80 €</td></tr>
<tr><td>Antidopage</td><td>99 €</td><td>polygraphe obligatoire, prix pas indiqué sur la page du show</td></tr>
</tbody></table></div>
<p>Ajoute le tan, le trajet, l'hôtel et la tenue. Le total réel est sur la page <a href="/premiere-competition/budget/">budget</a>.</p>
<h2>Quelles catégories ?</h2>
<p>Chez les hommes : Men's Physique, Classic Physique et Bodybuilding. Chez les femmes : Bikini, Figure, Fit Body et Women's Bodybuilding. Il y a aussi le bodybuilding en fauteuil roulant. Pas de Wellness à la WNBF. Pour choisir, lis la page <a href="/premiere-competition/categories/">catégories</a>.</p>
<p>Nouveau pour 2027 : le site mondial annonce une catégorie Fitness Model chez les femmes, avec moins de muscle et un physique moins sec qu'en Bikini. Les critères complets ne sont pas encore publiés, et elle n'est pas dans les classes de la Heroes Cup 2027.</p>
<p>En France, les classes sont Open, Novice (première compète ou jamais placé), Teen (15 à 19 ans), Junior (15 à 23 ans) et Masters (40 ans et plus). Avant 18 ans, il faut l'accord d'un parent. Le règlement mondial prévoit aussi une classe Debut : ta première fois dans une catégorie, toutes fédérations confondues. Elle n'existe pas à chaque show.</p>
<h2>Je peux concourir dans un autre pays que le mien ?</h2>
<p>Oui, mais c'est ta fédération nationale qui fixe la condition. Regarde sa règle avant de payer quoi que ce soit.</p>
<ul>
<li><strong>Tu dépends de la WNBF France</strong> : il faut un top 5 en France pour concourir à l'étranger, et un top 3 dans l'année pour les championnats du monde.</li>
<li><strong>Tu dépends de la WNBF Belgium</strong> : une place à la Lion Cup ouvre les autres compétitions WNBF pour une durée limitée. L'Europe et le Mondial demandent en plus une sélection faite à la Lion Cup. Demande-leur ta situation précise.</li>
<li><strong>Tu viens d'un autre pays et tu veux venir ici</strong> : prends la licence de la WNBF de ton pays. S'il n'y en a pas, la WNBF Belgium peut t'en donner une.</li>
</ul>
<h2>Comment on passe pro ?</h2>
<p>Tu gagnes ta catégorie en Open, et il faut assez d'athlètes dedans. Le règlement mondial 2026 demande au moins 8 athlètes en Men's Physique, en Classic, en Bodybuilding et en Bikini, 5 en Figure, en Fit Body et en Women's Bodybuilding, avec un jury d'au moins 7 juges. Les Masters ont leur propre carte pro, à partir de 5 athlètes. La carte est validée après un polygraphe et un test d'urine.</p>
<p>À la Heroes Cup, c'est le premier de chaque catégorie d'au moins 8 athlètes (5 en Fit Body). Sinon, c'est le vainqueur général de la catégorie, si les juges valident. En Belgique, la Lion Cup est la seule compétition qui donne accès au statut pro WNBF. Les cartes pro des autres fédérations ne sont pas reprises par la WNBF France.</p>
{cta_test}
""",
        "faq": [
            ("Comment prendre une licence WNBF en Belgique ?",
             "Sur wnbf.be. La licence coûte 69 € pour les citoyens belges et les résidents en Belgique. Celle vendue pour la Lion Cup 2027 est valable jusqu'au 31 décembre 2027. Elle se renouvelle ensuite automatiquement chaque 1er janvier, dès 2028."),
            ("Le tan est-il libre à la WNBF Belgium ?",
             "Non. Pour la Lion Cup, le tan passe par le prestataire officiel, Pro Tan. La réservation n'était pas encore ouverte le 22 décembre 2026."),
            ("Y a-t-il une pesée à la WNBF ?",
             "À la Heroes Cup, la pesée concerne seulement le Bodybuilding. Les autres catégories sont mesurées. Pour un autre show, lis le programme de l'organisateur."),
            ("Peut-on payer sur place à la Heroes Cup ?",
             "Non. Tout doit être payé avant, polygraphe et inscription compris, et le rendez-vous du polygraphe se prend à l'avance."),
        ],
        "sources": [
            ("WNBF, critères de jugement et règles 2026 (document officiel, en anglais)", "https://docs.google.com/document/d/151BXb00D9LTF9d7QIIKYlPcln3-Hexq5YDTrp6Vb7E4/"),
            ("WNBF, catégories et classes (site mondial, en anglais)", "https://worldnaturalbb.com/competitor-info/category-division-class-info/"),
            ("WNBF, carte pro et qualification aux Mondiaux (site mondial, en anglais)", "https://worldnaturalbb.com/competitor-info/pro-rules-worlds-qualification/"),
            ("WNBF, catégorie Fitness Model annoncée pour 2027 (en anglais)", "https://worldnaturalbb.com/competition-category/fitness-model/"),
            ("WNBF Belgium, Lion Cup 2027", "https://wnbf.be/"),
            ("WNBF France, règlement", "https://wnbf.fr/fr/reglement/"),
            ("WNBF France, antidopage", "https://wnbf.fr/en/anti-dopage"),
            ("WNBF France, Heroes Cup Pro 2027", "https://wnbf.fr/en/competitions/heroes-cup-pro-2027"),
            ("WNBF France, inscription Heroes Cup Pro 2027", "https://competitors.wnbf.fr/fr/register/heroes-cup-pro-2027"),
        ],
    },
    {
        "path": "/federations/afbbn/",
        "parent": "/federations/",
        "nav": "AFBBN",
        "carte": "La France, avec Physique Mania. Les amateurs sont contrôlés en cas de doute.",
        "updated": LU, "lu_le": LU, "lu": "Lues entre le 22 et le 25 décembre 2026.",
        "feds": ["afbbn"],
        "title": "AFBBN : compétitions 2027, règlement et contrôle antidopage",
        "description": "L'AFBBN, fédération française de culturisme naturel : dates 2027 (Le Perray, Watten, Montady), adhésion, catégories, contrôles et accès à Physique Mania.",
        "h1": "AFBBN : la fédération française de culturisme naturel",
        "lead": "L'AFBBN organise des compétitions naturelles en France depuis 2015. Elle fait partie de Physique Mania, avec la NCOBB belge, l'AECN espagnole et l'AINBB italienne.",
        "cta": "Vois si tu es prêt pour ce show",
        "body": """
<h2>Quelles sont les dates 2027 ?</h2>
<p>Trois rendez-vous en France. Celui de mai n'a pas encore de jour précis.</p>
{shows}
<h2>Qui est testé, et comment ?</h2>
<p>Chez les amateurs, le règlement prévoit un contrôle quand il y a un doute légitime. Ce n'est donc pas un test pour tout le monde. Les pros, eux, sont contrôlés obligatoirement.</p>
<ul>
<li>Dans ce cas, tu dois accepter le contrôle et laisser un chèque de caution de 300 € avant la compétition. Il t'est rendu si le test est négatif.</li>
<li>Un résultat positif ou un refus entraîne une radiation à vie.</li>
<li>Je n'ai trouvé aucun délai sans produit écrit dans le règlement. Pose-leur la question si tu es concerné.</li>
</ul>
<p>Le règlement de Physique Mania est plus strict : il prévoit des contrôles obligatoires dans toutes ses compétitions, et des contrôles surprises pendant la durée de la licence.</p>
<h2>Que faut-il pour s'inscrire ?</h2>
<p>Une adhésion annuelle à jour, et un certificat médical à présenter le jour J. Prends ton rendez-vous chez le médecin tôt, pas la dernière semaine.</p>
<h2>Quelles catégories ?</h2>
<ul>
<li><strong>Hommes</strong> : Bodybuilding, Men Athletic (un poids maximum selon ta taille), Classic, Men Physique, Men Fitness Model.</li>
<li><strong>Femmes</strong>, de la moins à la plus musclée : Bikini, Sport Model, Fitness Model, Figure, Women Physique, Miss Bodybuilding. Et le Wellness, à part, avec un bas du corps plus développé.</li>
<li><strong>Classes</strong> : First Time, Novice, Junior (moins de 25 ans), Senior, Master (40 ans et plus), Open.</li>
</ul>
<p>La classe First Time existe pour une première. Prends-la, tu seras face à des gens qui débutent comme toi.</p>
<h2>Comment c'est jugé ?</h2>
<p>Le règlement 2026 donne des pourcentages, c'est rare et c'est pratique pour savoir quoi travailler :</p>
<div class="tablewrap petit"><table><thead><tr><th>Catégorie</th><th>Masse</th><th>Définition</th><th>Symétrie</th><th>Posing</th></tr></thead><tbody>
<tr><td>Bodybuilding</td><td>33</td><td>33</td><td>33</td><td></td></tr>
<tr><td>Classic</td><td>25</td><td>25</td><td>30</td><td>20</td></tr>
<tr><td>Men Physique</td><td>25</td><td>20</td><td>35</td><td>20</td></tr>
</tbody></table></div>
<p>En Classic, il y a 12 poses, vacuum compris. En Men Physique, les cuisses ne sont pas évaluées.</p>
<p>Pas de routine en solo dans les fiches 2026 du Bodybuilding et du Classic : quarts de tour, poses imposées, puis le posedown tous ensemble.</p>
<h2>Où ça mène ?</h2>
<p>Le top 5 de chaque catégorie peut être sélectionné pour l'international avec Physique Mania. En 2027, l'Europe est à Valence en juin et le Mondial à Venise fin octobre.</p>
{cta_test}
""",
        "faq": [
            ("L'AFBBN est-elle une fédération testée ?",
             "En partie. Pour les amateurs, le règlement prévoit un contrôle en cas de doute légitime, à la charge de l'athlète. Les pros sont contrôlés obligatoirement. Un refus vaut une radiation à vie."),
            ("Un athlète belge peut-il concourir à l'AFBBN ?",
             "L'Inter Natural Cup de Watten est ouverte aux membres de l'AFBBN et aux licenciés des fédérations de Physique Mania, comme la NCOBB, avec l'autorisation de leur fédération. Pour les autres dates, demande à l'AFBBN."),
            ("Quelle différence entre l'AFBBN et la WNBF France ?",
             "Le contrôle surtout. La WNBF France fait passer le polygraphe à tous les athlètes et demande 10 ans sans stéroïdes. L'AFBBN contrôle les amateurs en cas de doute, et son règlement ne donne pas de délai."),
        ],
        "sources": [
            ("AFBBN, guide des catégories", "https://afbbn.fr/guide-categories-afbbn/"),
            ("AFBBN, fiche Bodybuilding hommes 2026 (PDF)", "https://afbbn.fr/wp-content/uploads/2025/12/BODY-homme-2026.pdf"),
            ("AFBBN, fiche Classic Physique 2026 (PDF)", "https://afbbn.fr/wp-content/uploads/2025/12/CLASSIC-PHYSIQUE-2026.pdf"),
            ("AFBBN, site officiel", "https://afbbn.fr/"),
            ("AFBBN, compte Instagram officiel", "https://www.instagram.com/afbbn_officiel/"),
            ("AFBBN, éthique et lutte antidopage", "https://afbbn.fr/ethique_afbbn_lutte_dopage/"),
            ("Règlement Physique Mania (PDF, en anglais)", "https://www-static.ncobb.com/wp-content/uploads/2026/10/NORMATIVA-PHYSIQUE-MANIA-EN-lowres.pdf"),
        ],
    },
    {
        "path": "/federations/ncobb/",
        "parent": "/federations/",
        "nav": "NCOBB",
        "carte": "La Belgique, à Bredene. Grand Prix en mai, championnat en octobre.",
        "updated": LU, "lu_le": LU,
        "feds": ["ncobb"],
        "title": "NCOBB : compétitions naturelles à Bredene en 2027 et tests",
        "description": "La NCOBB, fédération belge de bodybuilding naturel : Grand Prix du 23 mai 2027 et championnat du 23 octobre 2027 à Bredene, inscription, contrôles, tan.",
        "h1": "NCOBB : concourir en naturel à Bredene",
        "lead": "La NCOBB organise du bodybuilding naturel en Belgique depuis 1990. Elle a rejoint Physique Mania en 2025. Ses deux compétitions 2027 sont à Bredene, à côté d'Ostende.",
        "cta": "Vois si tu es prêt pour ce show",
        "body": """
<h2>Quelles sont les prochaines dates ?</h2>
<p>Le Grand Prix le 23 mai 2027, puis le championnat de Belgique le 23 octobre 2027.</p>
{shows}
<h2>Qui peut s'inscrire ?</h2>
<ul>
<li><strong>Grand Prix</strong> : ouvert à tous les athlètes naturels, belges ou non.</li>
<li><strong>Championnat de Belgique</strong> : seulement si tu résides officiellement en Belgique.</li>
</ul>
<p>L'âge minimum est de 16 ans.</p>
<h2>Comment se passe l'inscription au Grand Prix ?</h2>
<p>En ligne, au plus tard le 10 mai 2027. Le programme complet est publié le 11 mai. Le jour même, tu te présentes à 8 h au MEC Staf Versluys, Kapelstraat 76, et la compétition commence à 11 h.</p>
<h2>Qui est testé, et comment ?</h2>
<p>La NCOBB travaille avec NADO Vlaanderen et des laboratoires accrédités par l'Agence mondiale antidopage. Les contrôles peuvent tomber avant, pendant ou après la compétition.</p>
<ul>
<li>Un refus vaut une suspension et une exclusion.</li>
<li>Un test positif annule tes résultats de l'année et de l'année d'avant.</li>
<li>Le site ne dit pas combien d'athlètes sont testés, ni depuis combien de temps il faut être sans produit. Écris-leur si tu as un doute.</li>
</ul>
<h2>Quelles catégories et quelles classes ?</h2>
<p>Il y a des classes First Year, Under 21, Under 25, Novice, Master (40 ans et plus) et Open. Le règlement 2027 était encore en révision en décembre 2026, donc relis-le avant de choisir.</p>
<p>Un point à connaître : en Men's Physique « Muscular », la NCOBB demande 5 poses imposées, comme le double biceps et le side chest. Ça ne ressemble pas au Men's Physique de la WNBF, où les poses de bodybuilding sont interdites.</p>
<h2>À quoi faire attention avant le jour J ?</h2>
<ul>
<li><strong>Le tan</strong> : seuls les produits officiels sont admis. Pour les hommes, c'est la crème de la NCOBB (règle 2026).</li>
<li><strong>La tenue</strong> : tu montres toutes tes tenues à l'enregistrement.</li>
<li><strong>La musique</strong> : envoie-la dans les délais, sinon il y a un supplément.</li>
</ul>
<h2>Où ça mène ?</h2>
<p>Pour les athlètes belges, le Grand Prix qualifie pour le championnat d'Europe de Physique Mania (Valence, juin 2027). Le championnat de Belgique qualifie pour le Mondial (Venise, fin octobre 2027). Et en 2028, l'Europe est à Bredene.</p>
{cta_test}
""",
        "faq": [
            ("La NCOBB et la WNBF Belgium, c'est la même chose ?",
             "Non. Ce sont deux fédérations différentes, avec leurs propres licences, règles et compétitions. La NCOBB est à Bredene et fait partie de Physique Mania. La WNBF Belgium est l'affilié belge de la WNBF et organise la Lion Cup à Bruxelles."),
            ("Un Français peut-il concourir au Grand Prix NCOBB ?",
             "Oui, le Grand Prix est ouvert à tous les athlètes naturels. Si tu passes par l'AFBBN, elle demande d'abord un top 5 chez elle. Le championnat de Belgique, lui, est réservé aux résidents belges."),
            ("Y a-t-il une classe pour une première compétition ?",
             "Oui, la NCOBB prévoit des classes First Year et Novice. Vérifie qu'elles sont ouvertes dans ta catégorie au moment de t'inscrire."),
        ],
        "sources": [
            ("NCOBB, calendrier", "https://ncobb.com/calendar/"),
            ("NCOBB, Grand Prix 2027", "https://www.ncobb.com/grand-prix/"),
            ("NCOBB, règlements", "https://ncobb.com/regulations/"),
            ("NCOBB, conditions générales", "https://ncobb.com/terms-and-conditions"),
        ],
    },
    {
        "path": "/federations/npc-natural/",
        "parent": "/federations/",
        "nav": "NPC Natural",
        "feds": ["npc-natural"],
        "carte": "La route vers la carte pro IFBB en naturel. En Europe, test d'urine ou de sang.",
        "updated": LU, "lu_le": LU,
        "title": "NPC Natural en Europe : règles, tests, accès au Pro Qualifier",
        "description": "NPC Natural en Europe : comment on est testé, 3 ans sans produit, et le régional obligatoire en Belgique et en France avant un Pro Qualifier naturel.",
        "h1": "NPC Natural : ce qui change en Europe",
        "lead": "La NPC a des compétitions naturelles à côté de ses compétitions classiques. En Europe, c'est la NPC Worldwide, et ses règles ne sont pas celles des États-Unis. C'est là que beaucoup se trompent.",
        "cta": "Vois quelle fédération te correspond",
        "body": """
<h2>Et en France ?</h2>
<p>Le programme 2027 n'annonce que des régionaux à Toulouse, et ils ne sont pas naturels. Le plus proche en naturel, c'est Anvers, le 19 septembre 2027. Dates relevées le 22 décembre 2026.</p>
{shows}
<h2>Qui est testé, et comment ?</h2>
<p>En Europe, il faut toujours une analyse d'urine ou de sang. Le polygraphe peut s'ajouter, jamais la remplacer.</p>
<div class="tablewrap petit"><table><thead><tr><th>Show</th><th>Europe (NPC Worldwide)</th><th>États-Unis (NPC)</th></tr></thead><tbody>
<tr><td>Régional naturel</td><td>Au moins le vainqueur overall de chaque division open</td><td>Urine des vainqueurs open, ou polygraphe pour au moins la moitié des athlètes</td></tr>
<tr><td>Pro Qualifier naturel</td><td>Le top 2 de chaque division open</td><td>Urine et polygraphe</td></tr>
</tbody></table></div>
<p>Donc sur un régional, la plupart des athlètes ne sont pas testés. À toi de savoir si ça te convient.</p>
<h2>Depuis combien de temps faut-il être sans produit ?</h2>
<p>3 ans pour les anabolisants, les SARM, l'insuline et les peptides. Un traitement hormonal, même prescrit, ne permet pas de concourir en naturel. La première infraction vaut 2 ans de suspension, la deuxième une exclusion à vie.</p>
<h2>Je peux aller directement sur un Pro Qualifier ?</h2>
<p>Non, pas si tu vis en Belgique ou en France. Ces deux pays demandent de faire d'abord un régional naturel chez eux. C'est ton pays de résidence qui compte. Une seule exception : si les régionaux de ton pays tombent plus tard dans l'année et que tu en as déjà fait un l'année d'avant.</p>
<p>Si ton pays n'annonce aucun régional naturel, comme la France pour l'instant en 2027, écris à son représentant NPC Worldwide avant de réserver quoi que ce soit.</p>
<h2>Que faut-il pour s'inscrire ?</h2>
<p>Une adhésion NPC Worldwide, valable pour l'année civile, et avoir 18 ans. Pour une première, regarde la classe True Novice : elle est réservée à ceux qui n'ont jamais concouru en NPC Worldwide.</p>
<h2>Quelles catégories ?</h2>
<p>Chez les hommes : Men's Physique, Classic Physique et Bodybuilding. Chez les femmes, de la moins à la plus musclée : Fit Model, Bikini, Wellness, Figure, Women's Physique et Women's Bodybuilding.</p>
<h2>À quoi ça mène ?</h2>
<p>À la carte pro IFBB Pro League en naturel, par les Pro Qualifiers. Elle est validée une fois les résultats d'analyse reçus, environ 3 semaines après.</p>
{cta_test}
""",
        "faq": [
            ("La NPC Natural est-elle vraiment naturelle ?",
             "Elle contrôle par analyse, avec 3 ans sans produit exigés, mais pas tout le monde. En Europe, un régional teste au moins le vainqueur overall de chaque division open, et un Pro Qualifier teste le top 2 de chaque division open."),
            ("Quelle différence entre NPC et NPC Worldwide ?",
             "La NPC organise les compétitions aux États-Unis, la NPC Worldwide dans les autres pays. Pour le naturel, elles ont chacune leur règlement. Si tu vis en Belgique ou en France, lis celui de la NPC Worldwide."),
            ("NPC Natural ou WNBF pour une première ?",
             "La WNBF demande 10 ans sans stéroïdes, et en France chaque athlète passe au polygraphe. La NPC Natural demande 3 ans et teste surtout les premiers. Regarde aussi ce qui existe près de chez toi : en 2027, la Belgique a une date pour chacune, Bruxelles le 26 juin pour la WNBF et Anvers le 19 septembre pour la NPC Worldwide. En France, seule la WNBF en a annoncé une au 22 décembre 2026."),
        ],
        "sources": [
            ("NPC Worldwide, programme 2027", "https://www.ifbbpro.com/2027-npc-worldwide-contest-schedule/"),
            ("NPC Worldwide, règlement des compétitions naturelles", "https://www.ifbbpro.com/npc-worldwide/natural-contest-rules/"),
            ("NPC, règlement naturel aux États-Unis", "https://npcnewsonline.com/npc-ifbb-pro-natural-contest-rules/"),
        ],
    },
    {
        "path": "/federations/inba-pnba/",
        "parent": "/federations/",
        "nav": "INBA / PNBA",
        "carte": "Tests d'urine ou de sang, pas de polygraphe. Dates 2027 encore à confirmer.",
        "updated": LU, "lu_le": LU,
        "feds": ["inba-france", "inba-netherlands"],
        "title": "INBA / PNBA : tests et dates 2027 en France et aux Pays-Bas",
        "description": "L'INBA (amateurs) et la PNBA (pros) : tests d'urine ou de sang sans polygraphe, sanctions, dates 2027 en France et aux Pays-Bas, ce qui reste à confirmer.",
        "h1": "INBA et PNBA : ce qu'on sait, ce qui reste à confirmer",
        "lead": "L'INBA, c'est la partie amateur. La PNBA, c'est la ligue pro. Elles sont présentes dans beaucoup de pays, mais les infos pour la France et la Belgique sont rares. Je te dis ce qui est vérifié et ce qui ne l'est pas.",
        "cta": "Vois quelle fédération te correspond",
        "body": """
<h2>Je peux déjà réserver sur ces dates ?</h2>
<p>Pas encore. Les dates plus haut viennent d'un calendrier tiers et la fédération ne les a pas encore confirmées. Ne réserve ni hôtel ni train là-dessus.</p>
{shows}
<p>Je n'ai trouvé aucune date INBA en Belgique. Pour 2028, la fédération allemande GNBF annonce le Mondial INBA / PNBA à Kamen, du 16 au 18 juin.</p>
<h2>Qui est testé, et comment ?</h2>
<p>L'INBA teste par urine ou par sang, dans des laboratoires accrédités, et suit la liste de l'Agence mondiale antidopage. Elle n'utilise pas le polygraphe.</p>
<ul>
<li>Les contrôles sont aléatoires, en compétition et en dehors.</li>
<li>Les sanctions vont d'1 an à vie, et les noms sont publiés.</li>
<li>Je n'ai pas trouvé de délai sans produit écrit, ni la part d'athlètes testés sur un show.</li>
</ul>
<h2>Que demander avant de t'inscrire ?</h2>
<ol>
<li>La date et le lieu sont-ils confirmés par l'INBA de ce pays ?</li>
<li>Combien d'athlètes sont testés sur ce show ?</li>
<li>Le test est-il compris dans l'inscription ?</li>
<li>Quelles catégories et quelles classes débutants sont ouvertes ?</li>
</ol>
<h2>Polygraphe ou analyse : qu'est-ce qui vaut mieux ?</h2>
<p>Les deux ne cherchent pas la même chose. L'analyse cherche un produit dans ton corps aujourd'hui. Le polygraphe t'interroge sur les années d'avant, mais il ne trouve aucune molécule. C'est pour ça que certaines fédérations combinent les deux.</p>
{cta_test}
""",
        "faq": [
            ("Quelle différence entre l'INBA et la PNBA ?",
             "L'INBA est la partie amateur, la PNBA est la ligue professionnelle. Certains shows sont Pro-Am : amateurs et pros le même jour."),
            ("L'INBA utilise-t-elle le polygraphe ?",
             "Non. Elle annonce des tests d'urine ou de sang analysés par des laboratoires accrédités."),
            ("Y a-t-il une compétition INBA en France en 2027 ?",
             "Un Grand Prix de France est listé les 1er et 2 octobre 2027 à Saint-Brice-sous-Forêt par un calendrier tiers. Au 22 décembre 2026, je n'ai pas trouvé de confirmation de la fédération."),
        ],
        "sources": [
            ("INBA / PNBA, produits interdits et tests (page lue par extraits)", "https://naturalbodybuilding.com/banned-substances/"),
            ("GNBF, Mondial 2028 (en allemand)", "https://www.gnbf.de/"),
            ("Calendrier tiers des dates à confirmer", "https://www.zbodyfit.com/en/competition-asoc-calendar/2027/"),
        ],
    },
    # ---------------------------------------------------------------- première compétition
    {
        "path": "/premiere-competition/categories/",
        "parent": "/premiere-competition/",
        "nav": "Les catégories",
        "carte": "Men's Physique, Classic, Bodybuilding : ce qu'on juge et comment choisir.",
        "updated": "2026-12-26", "lu_le": LU, "lu": "Lues entre le 22 et le 26 décembre 2026.",
        "title": "Quelle catégorie choisir en bodybuilding naturel ?",
        "description": "Les catégories du bodybuilding naturel : tenue, poses, ce que les juges regardent, différences entre WNBF, NPC, AFBBN et NCOBB, et comment choisir.",
        "h1": "Quelle catégorie choisir pour ta première compète",
        "lead": "Commence par celle qui te donne envie. Ensuite regarde ta ligne, puis ton niveau de masse. Et vérifie toujours dans le règlement de ta fédération : le même nom ne veut pas dire les mêmes poses.",
        "cta": "Trouve ta catégorie avec le test",
        "body": """
<h2>Les 3 catégories, critère par critère</h2>
<p>Avec les règles de la WNBF.</p>
<div class="tablewrap"><table><thead><tr><th></th><th>Men's Physique</th><th>Classic Physique</th><th>Bodybuilding</th></tr></thead><tbody>
<tr><td><strong>On cherche</strong></td><td>Un V marqué, une taille fine, un physique athlétique et équilibré</td><td>Les lignes et les proportions, avec du muscle et une taille fine</td><td>Le plus de muscle, de densité et de condition, sans point faible</td></tr>
<tr><td><strong>La note</strong></td><td>2 rounds : symétrie et tonus, puis présentation (short, allure, marche)</td><td>Symétrie 50 %, muscle 25 %, présentation&nbsp;25 %</td><td>Symétrie 50 %, muscle et condition&nbsp;50 %</td></tr>
<tr><td><strong>Tenue</strong></td><td>Short de scène au-dessus du genou, 15 à 28 cm d'entrejambe</td><td>Slip noir sans motif, 5 à 11,4 cm de large sur le côté. Le slip de bodybuilding est refusé</td><td>Slip de posing en V, d'une seule couleur, ni brillant ni transparent</td></tr>
<tr><td><strong>Poses</strong></td><td>4 quarts de tour, une main sur la hanche</td><td>4 quarts de tour, 5 poses imposées, 2 poses au choix</td><td>4 quarts de tour, 9 poses imposées</td></tr>
<tr><td><strong>Passage seul</strong></td><td>30 secondes de présentation, parfois 15 dans les gros shows</td><td>Routine de 60 secondes, surtout des poses de Classic</td><td>Routine de 60 secondes, qui ne compte pas dans le classement</td></tr>
</tbody></table></div>
<h2>Comment choisir ?</h2>
<ol>
<li><strong>Ton goût.</strong> Tu vas poser dans cette catégorie tous les jours pendant des mois. Prends celle que tu as envie de montrer.</li>
<li><strong>Ta ligne.</strong> Le Classic va souvent bien aux physiques longs, le Bodybuilding aux physiques plus compacts.</li>
<li><strong>Ton niveau de masse.</strong> Le Bodybuilding en demande le plus. Sois honnête avec toi, ou demande à quelqu'un de l'être.</li>
</ol>
<h2>Mes jambes sont en retard, je fais du Men's Physique ?</h2>
<p>Pas forcément. Le short cache une partie des cuisses, mais tes mollets se voient et tes jambes comptent dans l'équilibre. Un bas du corps en retard, ça se travaille, quelle que soit la catégorie. Choisis d'abord ce que tu veux présenter.</p>
<p>Ça dépend aussi de la fédération : à l'AFBBN, le règlement 2026 dit que les cuisses ne sont pas évaluées en Men Physique. À la WNBF, les critères écrits décrivent surtout le haut du corps, mais ils demandent un physique équilibré, et tes mollets se montrent de profil et de dos.</p>
<h2>Et chez les femmes ?</h2>
<p>De la moins à la plus musclée :</p>
<ul>
<li><strong>WNBF</strong> : Bikini, Figure, Fit Body, Women's Bodybuilding. Pour 2027, le site mondial annonce aussi le Fitness Model, en dessous du Bikini.</li>
<li><strong>NPC</strong> : Fit Model, Bikini, Wellness, Figure, Women's Physique, Women's Bodybuilding.</li>
</ul>
<p>Attention aux noms : le Fit Body de la WNBF est très musclé, le Fit Model de la NPC est la catégorie la moins musclée. Et la WNBF n'a pas de Wellness.</p>
<h2>Les règles changent d'une fédération à l'autre ?</h2>
<p>Oui, et ça peut te coûter cher en points. Quatre exemples :</p>
<ul>
<li>La routine de 60 secondes existe en Classic et en Bodybuilding à la WNBF et à la NPC. Pas à l'AFBBN en 2026.</li>
<li>En Men's Physique, les poses de bodybuilding sont interdites à la WNBF. La NCOBB, elle, en impose 5 dans sa version « Muscular ».</li>
<li>Le vacuum est au choix en Classic à la WNBF. À l'AFBBN, il fait partie des poses demandées.</li>
<li>L'AFBBN a une catégorie Men Athletic, avec un poids maximum selon ta taille.</li>
</ul>
<h2>Quelle classe pour une première ?</h2>
<p>Une classe débutants si elle existe : tu es comparé à des gens de ton niveau. Les noms changent.</p>
<div class="tablewrap petit"><table><thead><tr><th>Fédération</th><th>Débutants</th><th>Jeunes</th><th>Masters</th></tr></thead><tbody>
<tr><td>WNBF France</td><td>Novice</td><td>Teen 15-19 ans, Junior 15-23 ans</td><td>40 ans et plus</td></tr>
<tr><td>AFBBN</td><td>First Time, Novice</td><td>Junior, moins de 25 ans</td><td>40 ans et plus</td></tr>
<tr><td>NCOBB</td><td>First Year, Novice</td><td>Under 21, Under 25</td><td>40 ans et plus</td></tr>
<tr><td>NPC Worldwide</td><td>True Novice</td><td>Junior 18-23 ans</td><td>35 ans et plus</td></tr>
</tbody></table></div>
<p>À la WNBF, le règlement mondial prévoit aussi une classe Debut : ta première fois dans une catégorie, toutes fédérations confondues. Elle n'existe pas à chaque show. Le règlement autorise aussi à s'inscrire dans deux classes le même jour, par exemple Novice et Open.</p>
{cta_test}
""",
        "faq": [
            ("Peut-on faire deux catégories le même jour ?",
             "Souvent oui, avec un supplément. Mais ça fait deux fois plus de poses à maîtriser et deux tenues. Pour une première, une seule catégorie bien préparée suffit."),
            ("Les jambes comptent-elles en Men's Physique ?",
             "Oui dans l'équilibre général : tes mollets sont visibles et le short ne cache qu'une partie des cuisses. À l'AFBBN, le règlement 2026 précise que les cuisses ne sont pas évaluées dans cette catégorie."),
            ("Le vacuum est-il obligatoire en Classic Physique ?",
             "Ça dépend de la fédération. À la WNBF, il est au choix. À l'AFBBN, il fait partie des 12 poses du règlement 2026."),
        ],
        "sources": [
            ("WNBF, critères de jugement et règles 2026 (document officiel, en anglais)", "https://docs.google.com/document/d/151BXb00D9LTF9d7QIIKYlPcln3-Hexq5YDTrp6Vb7E4/"),
            ("WNBF, catégories et classes (site mondial, en anglais)", "https://worldnaturalbb.com/competitor-info/category-division-class-info/"),
            ("WNBF, catégorie Fitness Model annoncée pour 2027 (en anglais)", "https://worldnaturalbb.com/competition-category/fitness-model/"),
            ("AFBBN, guide des catégories", "https://afbbn.fr/guide-categories-afbbn/"),
            ("WNBF Australia, critères du Figure (en anglais)", "https://wnbfaustralia.com/divisions/figure"),
            ("NPC, catégorie Fit Model (en anglais)", "https://npcnewsonline.com/fit-model/"),
            ("WNBF Australia, critères et poses par catégorie", "https://wnbfaustralia.com/divisions/mens-physique"),
            ("WNBF France, catégories", "https://wnbf.fr/en/categories"),
            ("AFBBN, site officiel", "https://afbbn.fr/"),
            ("NCOBB, règlements", "https://ncobb.com/regulations/"),
            ("NPC Worldwide, règlement naturel", "https://www.ifbbpro.com/npc-worldwide/natural-contest-rules/"),
        ],
    },
    {
        "path": "/premiere-competition/combien-de-temps/",
        "parent": "/premiere-competition/",
        "nav": "La durée d'une prépa",
        "carte": "16 à 30 semaines de sèche, et la date de départ pour chaque show de 2027.",
        "updated": LU, "lu_le": LU,
        "title": "Combien de temps dure une prépa en bodybuilding naturel ?",
        "description": "Une sèche de compétition au naturel dure 16 à 30 semaines selon ton point de départ. Quand commencer pour chaque show 2027 en Belgique et en France.",
        "h1": "Combien de temps dure une prépa au naturel",
        "lead": "Compte 16 à 30 semaines de sèche. Ça dépend de ton taux de gras au départ et de ton expérience. Et mieux vaut commencer trop tôt que trop tard.",
        "cta": "Vois si tu peux lancer ta prépa",
        "body": """
<h2>16 ou 30 semaines : où je me situe ?</h2>
<ul>
<li><strong>16 à 24 semaines</strong> : ton gras est déjà bas quand tu commences.</li>
<li><strong>24 semaines ou plus</strong> : tu sors d'une longue prise de masse, ou tu pars de plus haut.</li>
<li><strong>Vers 30 semaines</strong> : tu as beaucoup à perdre, ou c'est ta première et tu ne sais pas encore comment ton corps réagit.</li>
</ul>
<p>Au naturel, sécher trop vite, c'est risquer de perdre du muscle. Le temps, c'est ta marge.</p>
<h2>Quand commencer pour un show de 2027 ?</h2>
<p>Voilà le début de sèche selon la durée, pour les shows confirmés en Belgique et en France.</p>
{departs}
<p>Idéalement, tu es prêt jusqu'à 4 semaines avant le show, surtout pour une première. Si tu veux cette marge, avance la date d'autant.</p>
<h2>La date de départ est déjà passée ?</h2>
<p>Alors prends un show plus tard. C'est frustrant, mais une prépa trop courte te fait couper plus fort, dormir moins bien et arriver pas prêt. Un show d'automne te laisse le temps de bien faire.</p>
<h2>Et avant la sèche ?</h2>
<p>C'est la plus longue partie. Avant de lancer le compte à rebours, vérifie ces points :</p>
<ul>
<li>Ton poids est à 15 % au plus au-dessus de ton poids de scène estimé.</li>
<li>Tu suis ton entraînement et ton alimentation depuis 2 à 3 mois sans décrocher.</li>
<li>Si tu as déjà fait une prépa, elle est finie depuis au moins 12 mois.</li>
<li>Ton rapport à la nourriture est sain.</li>
<li>Ton budget est prévu.</li>
<li>Ton posing est commencé.</li>
</ul>
<p>S'il t'en manque un, ce n'est pas fini pour toi. Ça te dit quoi régler d'abord.</p>
<h2>Combien de shows dans la même saison ?</h2>
<p>Pour une première prépa, 2 à 3 au plus. Tu profites de ta forme sans la tirer pendant des mois. Regarde les dates proches dans le <a href="/competitions-naturelles/">calendrier</a>.</p>
<h2>Et après le show ?</h2>
<p>Prévois plusieurs mois pour récupérer : 1 à 6 selon un groupe d'experts. Ton poids remonte, en partie du gras, et c'est attendu. Cette phase fait partie de la prépa : note-la dans ton agenda dès le départ, avec un débrief à tête reposée.</p>
{cta_test}
""",
        "faq": [
            ("Peut-on préparer une compétition de bodybuilding en 12 semaines ?",
             "Au naturel, c'est court. Il faudrait partir déjà très sec. La plupart du temps, il faut 16 à 30 semaines, et un show plus tard est un meilleur choix qu'une sèche trop rapide."),
            ("Combien d'années d'entraînement avant une première compétition ?",
             "Il n'y a pas de chiffre obligatoire. Ce qui compte, c'est ta base de muscle, ton suivi et la catégorie que tu vises. Les classes débutants existent pour ça."),
            ("Peut-on travailler ou étudier pendant une prépa ?",
             "Oui, la plupart des athlètes naturels le font. La prépa doit s'adapter à ton emploi du temps. Regarde quand même tes grosses périodes, comme les examens ou un déménagement, avant de choisir ta date."),
        ],
        "sources": [
            ("Avis de 15 experts sur la récupération après une compétition (en anglais)", "https://pubmed.ncbi.nlm.nih.gov/41549835/"),
            ("Suivi de 19 compétiteurs naturels après la scène (en anglais)", "https://pubmed.ncbi.nlm.nih.gov/42175739/"),
        ],
    },
    {
        "path": "/premiere-competition/budget/",
        "parent": "/premiere-competition/",
        "nav": "Le budget",
        "carte": "Ce que coûte un show, poste par poste, avec deux exemples de 2027.",
        "updated": LU, "lu_le": LU,
        "title": "Budget d'une compétition de bodybuilding naturel : le vrai coût",
        "description": "Combien coûte une compétition de bodybuilding naturel : 275 à 535 € pour monter sur scène, 600 à 1 000 € avec trajet, hôtel et tenue. Prix 2027.",
        "h1": "Combien coûte une première compète",
        "lead": "Environ 400 € pour monter sur scène. Compte plutôt 600 à 1 000 € par show avec le trajet, l'hôtel et la tenue.",
        "cta": "Vois si tu es prêt à te lancer",
        "body": """
<h2>Qu'est-ce que je paie pour monter sur scène ?</h2>
<div class="tablewrap petit"><table><thead><tr><th>Poste</th><th>Prix indicatif</th></tr></thead><tbody>
<tr><td>Licence de la fédération</td><td>50 à 100 €</td></tr>
<tr><td>Inscription, 1 catégorie</td><td>100 à 185 €</td></tr>
<tr><td>Test antidopage</td><td>45 à 100 €</td></tr>
<tr><td>Tan</td><td>80 à 150 €</td></tr>
<tr><td><strong>Total</strong></td><td><strong>275 à 535 €</strong></td></tr>
</tbody></table></div>
<h2>Ce qu'on oublie de compter</h2>
<ul>
<li><strong>Le trajet et l'hôtel.</strong> Souvent 1 ou 2 nuits, parce que l'enregistrement ou le polygraphe se fait la veille ou avant.</li>
<li><strong>La tenue.</strong> Environ 40 € pour un slip, environ 44 € pour un short de scène. Les maillots femmes coûtent souvent bien plus.</li>
<li><strong>Le pass de ton coach</strong>, s'il vient en coulisses : 99 € à la Heroes Cup, 100 € à la Lion Cup.</li>
<li><strong>Les places pour tes proches.</strong></li>
<li><strong>Une 2e catégorie</strong>, si tu en fais deux.</li>
</ul>
<p>C'est avec tout ça que tu arrives à 600 à 1 000 € par show.</p>
<h2>Deux exemples avec les prix 2027</h2>
<div class="tablewrap petit"><table><thead><tr><th>Amateur, 1 catégorie</th><th>Lion Cup, Bruxelles</th><th>Heroes Cup, Montargis</th></tr></thead><tbody>
<tr><td>Licence</td><td>69 €</td><td>69 €</td></tr>
<tr><td>Inscription</td><td>129 € (membre)</td><td>119 €</td></tr>
<tr><td>Antidopage</td><td>99 €</td><td>pas indiqué sur la page du show</td></tr>
<tr><td><strong>Avant le tan</strong></td><td><strong>297 €</strong></td><td><strong>188 €, plus le test s'il n'est pas compris</strong></td></tr>
</tbody></table></div>
<p>Ces prix ont été lus le 22 décembre 2026. Vérifie-les sur le site de la fédération avant de faire ton calcul.</p>
<h2>Comment payer moins ?</h2>
<ul>
<li>Choisis un show à moins de 2 heures de chez toi.</li>
<li>Fais une seule catégorie.</li>
<li>Inscris-toi à temps : certaines fédérations ajoutent des frais pour les retards.</li>
<li>Partage la chambre avec un autre athlète ou avec celui qui t'accompagne.</li>
<li>Réserve un hôtel annulable tant que ton inscription n'est pas validée.</li>
</ul>
<h2>Quand est-ce que ça se paie ?</h2>
<p>Presque tout avant le show. À la Heroes Cup, par exemple, aucun paiement n'est accepté sur place. Mets l'argent de côté dès le début de ta sèche, comme ça tu n'y penses plus à la fin.</p>
<p>Il reste ce que tu dépenses pendant la prépa : la salle, la nourriture, un suivi si tu en prends un. Compte-les à part.</p>
{cta_test}
""",
        "faq": [
            ("Combien coûte une compétition de bodybuilding naturel ?",
             "De 275 à 535 € pour la licence, l'inscription, le test antidopage et le tan, soit environ 400 €. Avec le trajet, l'hôtel et la tenue, compte plutôt 600 à 1 000 € par show."),
            ("Peut-on faire son tan soi-même ?",
             "Ça dépend du show. La Lion Cup et la NCOBB imposent leur tan officiel. Lis le règlement avant d'acheter un produit."),
            ("Est-ce qu'on gagne de l'argent en compétition amateur ?",
             "En général non. Les primes en argent concernent surtout les pros. Vois ton budget comme celui d'un projet personnel."),
        ],
        "sources": [
            ("WNBF Belgium, Lion Cup 2027", "https://wnbf.be/"),
            ("WNBF France, Heroes Cup Pro 2027", "https://wnbf.fr/en/competitions/heroes-cup-pro-2027"),
            ("NCOBB, règlements", "https://ncobb.com/regulations/"),
        ],
    },
    {
        "path": "/premiere-competition/jour-j/",
        "parent": "/premiere-competition/",
        "nav": "Le jour J",
        "carte": "Le déroulé de la journée, ton sac et ce qu'il ne faut pas changer.",
        "updated": "2026-12-26", "lu_le": LU, "lu": "Lues entre le 22 et le 26 décembre 2026.",
        "title": "Jour J d'une compétition de bodybuilding : déroulé, sac, erreurs",
        "description": "Le jour d'une compétition de bodybuilding naturel : enregistrement, polygraphe, tan, préjugements, finales. La liste du sac, ce qu'il ne faut pas changer.",
        "h1": "Le jour J : comment ça se passe",
        "lead": "Le travail est fait. Ce jour-là, tu suis le programme, tu ne testes rien de nouveau et tu profites. Voilà à quoi t'attendre.",
        "cta": "Prépare ta première compète",
        "body": """
<h2>Dans quel ordre se passe la journée ?</h2>
<ol>
<li><strong>L'enregistrement.</strong> Parfois la veille. On vérifie tes papiers et ta tenue, tu reçois ton numéro.</li>
<li><strong>La pesée ou la mesure</strong>, selon ta catégorie.</li>
<li><strong>Le contrôle antidopage.</strong> Le polygraphe se fait souvent avant le jour du show, comme à la WNBF France. L'urine se fait souvent après ton passage.</li>
<li><strong>Le tan.</strong> Le nombre de couches dépend du prestataire. Souvent une la veille et une le jour même.</li>
<li><strong>L'échauffement</strong>, environ 30 minutes avant de monter.</li>
<li><strong>Le préjugement.</strong> Les juges comparent les athlètes en ligne : quarts de tour, puis poses.</li>
<li><strong>Les finales.</strong> Ton passage seul, puis les résultats.</li>
</ol>
<p>Les horaires bougent presque toujours. Arrive tôt et garde de quoi t'occuper. Selon le show, le préjugement et les finales sont séparés, ou tout s'enchaîne d'une traite.</p>
<h2>Un exemple réel</h2>
<p>À la Heroes Cup 2027, à Montargis, le polygraphe se passe sur rendez-vous du mercredi au vendredi. Le vendredi, tu fais ton enregistrement entre 10 h et 16 h, puis tu as la réunion des athlètes à 18 h. Les femmes et le Men's Physique passent le samedi, le Classic et le Bodybuilding le dimanche. Donc si tu viens de loin, prévois au moins une nuit sur place.</p>
<h2>Qu'est-ce que je mets dans mon sac ?</h2>
<div class="colonnes">
<div><h3>Pour la scène</h3><ul><li>Ta tenue, et une de rechange si tu peux</li><li>Tes papiers et ta licence</li><li>Ta musique, sur ton téléphone aussi</li><li>Tes élastiques pour le pump</li><li>Le shine, si ta fédération l'accepte</li></ul></div>
<div><h3>Pour manger</h3><ul><li>Tes repas déjà pesés</li><li>Des couverts et du sel</li><li>Une petite balance</li><li>Ta gourde et de l'eau</li></ul></div>
<div><h3>Pour attendre</h3><ul><li>Des vêtements noirs et amples, à cause du tan</li><li>Des claquettes</li><li>Un tapis, un coussin, une couverture</li><li>Des serviettes et des lingettes</li><li>Un chargeur, et de quoi te filmer</li></ul></div>
</div>
<h2>Qu'est-ce qu'il ne faut surtout pas faire ?</h2>
<ul>
<li><strong>Manger un aliment nouveau.</strong> Tu manges ce que tu connais.</li>
<li><strong>Couper l'eau ou prendre un diurétique.</strong> C'est dangereux, et les diurétiques sont interdits en naturel.</li>
<li><strong>Changer ton plan parce qu'un autre athlète fait autrement.</strong></li>
<li><strong>T'épuiser à l'échauffement.</strong> Tu montes pour poser, pas pour faire une séance.</li>
</ul>
<h2>Comment gérer le stress ?</h2>
<p>Le but, c'est de kiffer. Les gens dans la salle te jugent beaucoup moins que toi tu te juges. Respire, souris, et tiens tes poses jusqu'au bout, même quand les juges regardent quelqu'un d'autre.</p>
<p>Viens avec quelqu'un si tu peux. Il s'occupe du sac, des horaires et du téléphone, et toi tu restes dans ton truc.</p>
<h2>Et une fois que c'est fini ?</h2>
<p>Demande ton retour des juges, ça te dit quoi travailler. Mais passe par la voie officielle : à la WNBF, écrire en privé à un juge à propos du jugement est interdit, et le règlement prévoit une disqualification à vie. La réunion des athlètes t'explique comment le retour arrive.</p>
<p>Profite de la soirée. Ensuite, tu remontes de façon organisée, et tu fais le bilan quelques jours plus tard, à froid.</p>
{cta_test}
""",
        "faq": [
            ("Combien de temps dure une journée de compétition ?",
             "Souvent du matin au soir. Entre l'enregistrement, le préjugement et les finales, il y a beaucoup d'attente. Prévois tes repas pour toute la journée."),
            ("Que se passe-t-il si les juges ne m'appellent pas dans les premiers ?",
             "Ça ne dit pas forcément ton classement. Les juges comparent par groupes, et le règlement de la WNBF le précise : ils peuvent te déplacer pour l'éclairage, ou mettre un premier évident de côté pour départager les suivants. Reste bien placé et garde ta pose, tu es toujours regardé."),
            ("Peut-on venir seul à sa première compétition ?",
             "Oui, mais c'est plus confortable à deux. Si quelqu'un t'accompagne en coulisses, il lui faut souvent un pass coach payant."),
        ],
        "sources": [
            ("WNBF, critères de jugement et règles 2026 (document officiel, en anglais)", "https://docs.google.com/document/d/151BXb00D9LTF9d7QIIKYlPcln3-Hexq5YDTrp6Vb7E4/"),
            ("WNBF France, programme de la Heroes Cup Pro 2027", "https://wnbf.fr/en/competitions/heroes-cup-pro-2027"),
        ],
    },
    {
        "path": "/premiere-competition/posing/",
        "parent": "/premiere-competition/",
        "nav": "Le posing",
        "carte": "Les poses de chaque catégorie en photo, et comment t'entraîner chaque jour.",
        "updated": "2026-12-26", "lu_le": LU, "lu": "Lues entre le 22 et le 26 décembre 2026.",
        "title": "Posing en bodybuilding naturel : les poses par catégorie",
        "description": "Le posing pour une première compétition : les poses imposées en Men's Physique, Classic et Bodybuilding en photos, quand commencer, 10 minutes par jour.",
        "h1": "Le posing : quoi travailler et quand commencer",
        "lead": "Commence maintenant, pas à 8 semaines du show. 10 à 15 minutes par jour suffisent. Sur scène, on ne note pas ton physique, on note ce que tu en montres.",
        "cta": "Vois où tu en es avec le test",
        "body": """
<h2>Comment m'entraîner chaque jour ?</h2>
<ol>
<li><strong>Tous les jours, 10 à 15 minutes.</strong> Après ta séance, tu es déjà chaud.</li>
<li><strong>Tiens chaque pose 20 à 30 secondes.</strong> Sur scène, les juges prennent leur temps.</li>
<li><strong>Travaille aussi les transitions.</strong> Les quarts de tour se font toujours vers la droite.</li>
<li><strong>Filme-toi une fois par semaine.</strong> Corps entier, téléphone à hauteur des hanches, lumière de face.</li>
<li><strong>Entraîne-toi sans miroir.</strong> Sur scène, il n'y en a pas.</li>
</ol>
<p>Plus le show approche, plus tu en fais.</p>
<h2>L'erreur à éviter dans ta catégorie</h2>
<ul>
<li><strong>Men's Physique : te contracter comme en bodybuilding.</strong> Ça doit avoir l'air facile. À la WNBF, tu fais 4 quarts de tour, une main sur la hanche, puis un passage seul de 30 secondes, parfois 15 dans les gros shows. Pendant ce passage, pas de pose tenue plus de 3 secondes.</li>
<li><strong>Classic Physique : faire les versions du bodybuilding.</strong> À la WNBF, le double biceps de face se présente asymétrique : une jambe sur le côté, une main ouverte ou la hanche décalée. Le side chest se fait poings contre la hanche. Tu fais 4 quarts de tour, 5 poses imposées, puis 2 au choix, sans lat spread ni most muscular.</li>
<li><strong>Bodybuilding : oublier les jambes.</strong> Elles se jugent sur chaque pose, alors contracte depuis les pieds. À la WNBF, tu fais 4 quarts de tour, puis les 9 poses imposées, dans l'ordre des photos plus haut.</li>
</ul>
<p>Avant ton show, compare toujours avec le règlement de ta fédération, parce que les poses changent.</p>
<h2>Et la routine libre ?</h2>
<p>Ça dépend de ta fédération, pas seulement de ta catégorie :</p>
<ul>
<li><strong>WNBF, en Bodybuilding</strong> : 60 secondes en musique. Elle ne compte pas dans ton classement. Dans les gros shows, seuls certains athlètes la font. Pas de vulgarité dans ta musique.</li>
<li><strong>WNBF, en Classic</strong> : 60 secondes, après le préjugement. Surtout des poses de Classic, sans accessoire. Là, le règlement ne dit pas qu'elle est hors classement, et ta présentation vaut 25 % de la note : soigne-la.</li>
<li><strong>NPC</strong> : 60 secondes au plus, en Classic et en Bodybuilding, pendant les finales. Parfois seulement pour les premiers.</li>
<li><strong>AFBBN</strong> : pas de routine en solo en 2026. Tu fais tes poses, puis le posedown.</li>
<li><strong>NCOBB</strong> : la page du Grand Prix annonce une musique de routine, sans les détails pour l'instant.</li>
</ul>
<p>En Men's Physique, il n'y en a pas : tu as ton passage seul. Si tu as une routine, choisis des poses qui montrent tes points forts, et évite celles qui montrent le reste. Envoie ta musique dans les délais de l'organisateur.</p>
{cta_test}
""",
        "faq": [
            ("Combien de temps avant une compétition faut-il commencer le posing ?",
             "Dès que tu as l'idée de concourir. À 8 semaines du show, c'est trop tard pour que ça devienne naturel. 10 à 15 minutes par jour, sur plusieurs mois, ça change tout."),
            ("Peut-on apprendre le posing seul ?",
             "Tu peux apprendre les poses seul, avec des photos et la vidéo. Pour les détails, un regard extérieur aide beaucoup, parce que tu ne vois pas tes propres erreurs."),
            ("Le posing compte-t-il dans la note ?",
             "Oui, directement ou non. À la WNBF, la présentation vaut 25 % de la note en Classic, et c'est le deuxième round en Men's Physique. En Bodybuilding, le posing n'est pas noté lui-même, mais il change ce que les juges voient de ta symétrie et de ton muscle. À l'AFBBN, il vaut 20 % de la note en Classic et en Men Physique en 2026."),
        ],
        "sources": [
            ("WNBF, critères de jugement et règles 2026 (document officiel, en anglais)", "https://docs.google.com/document/d/151BXb00D9LTF9d7QIIKYlPcln3-Hexq5YDTrp6Vb7E4/"),
            ("NPC, règles du Bodybuilding (en anglais)", "https://npcnewsonline.com/official-bodybuilding-rules/"),
            ("NPC, règles du Classic Physique (en anglais)", "https://npcnewsonline.com/classic-physique/"),
            ("AFBBN, fiche Bodybuilding hommes 2026 (PDF)", "https://afbbn.fr/wp-content/uploads/2025/12/BODY-homme-2026.pdf"),
            ("AFBBN, fiche Classic Physique 2026 (PDF)", "https://afbbn.fr/wp-content/uploads/2025/12/CLASSIC-PHYSIQUE-2026.pdf"),
            ("NCOBB, Grand Prix 2027", "https://www.ncobb.com/grand-prix/"),
            ("WNBF Australia, poses du Men's Physique", "https://wnbfaustralia.com/divisions/mens-physique"),
            ("WNBF Australia, poses du Classic Physique", "https://wnbfaustralia.com/divisions/classic-physique"),
            ("WNBF Australia, poses du Bodybuilding", "https://wnbfaustralia.com/divisions/bodybuilding"),
            ("AFBBN, site officiel", "https://afbbn.fr/"),
        ],
    },
]
