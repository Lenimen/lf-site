# Le dessin de toutes les pages sauf l'accueil et la première compète (25/12/2026).
# Le texte complet reste dans pages.py et pages_phase2.py : ici on décide ce qui se voit d'abord.
# Chaque page : "grand" (titre affiché), "accroche" (une phrase), puis au choix "faits", "photo", "bouton" et
# "corps" (les blocs interactifs). Tout le reste du texte se range dans « Le détail », replié question par question.
# "faq_sans" : questions retirées parce que la réponse est déjà juste au-dessus (demande de Leni, 25/12/2026).
# Mêmes champs que pages_vitrine.py, plus {shows}, {calendrier}, {outil_posing}, {outil_budget}, {outil_depart}.


def onglets(nom, choix):
    return '<div class="onglets">' + "".join(
        f'<label><input type="radio" name="{nom}" value="{v}"{" checked" if i == 0 else ""}>{t}</label>'
        for i, (v, t) in enumerate(choix)) + "</div>"


def trio(suite, debut):
    """Les 3 catégories hommes : les 3 physiques côte à côte, puis celui qu'on touche (l'onglet ou la photo) seul sur l'estrade."""
    radios = "".join(f'<label><input type="radio" name="cat" id="cat-{v}" value="{v}">{t}</label>' for v, t in CATS)
    photos = "".join(corps_image(img, f"Leni en {n}", f' data-v="{v}"') for v, img, n in
                     [("mp", "mp-face", "Men's Physique, de face"), ("cp", "cp-double", "Classic Physique, double biceps de face"),
                      ("bb", "bb-double", "Bodybuilding, double biceps de face")])
    touches = "".join(f'<label for="cat-{v}">{t}</label>' for v, t in CATS)
    return f"""<fieldset class="choix corps trio">
<legend class="cache">Touche une catégorie</legend>
<div class="onglets">{radios}</div>
<div class="scene">{photos}<div class="touches" aria-hidden="true">{touches}</div></div>
<div class="fiche debut"><h3>Laquelle te donne envie ?</h3><p>{debut}</p></div>
{suite}
</fieldset>"""


def cases(cle, titre, items):
    """Une liste à cocher, gardée sur le téléphone de la personne."""
    return (f'<fieldset class="cases" data-cases="{cle}"><legend>{titre} <span data-fait></span></legend>'
            + "".join(f'<label><input type="checkbox">{t}</label>' for t in items) + "</fieldset>")


def echelle(v, noms, note):
    li = "".join(f"<li>{n}</li>" for n in noms)
    return f'<div class="fiche" data-v="{v}"><ol class="echelle" style="--n:{len(noms)}">{li}</ol><p>{note}</p></div>'


POSES = {"mp": [("Face", "mp-face"), ("Profil", "mp-profil"), ("Dos", "mp-dos"), ("Autre profil", "mp-profil2")],
         "cp": [("Double biceps de face", "cp-double"), ("Side chest, poings joints", "cp-cote"), ("Side triceps", "cp-triceps"),
                ("Double biceps de dos", "cp-dos"), ("Abdos et cuisses", "cp-abdos"), ("Au choix : le vacuum", "cp-vacuum")],
         "bb": [("Double biceps de face", "bb-double"), ("Front lat spread", "bb-lat"), ("Side chest", "bb-cote"), ("Side triceps", "bb-triceps"),
                ("Double biceps de dos", "bb-dos"), ("Back lat spread", "bb-lat-dos"), ("Abdos et cuisses", "bb-abdos"),
                ("Most muscular, mains sur les hanches", "bb-hanches"), ("Most muscular, version crab", "bb-crab")]}
CATS = [("mp", "Men's Physique"), ("cp", "Classic"), ("bb", "Bodybuilding")]


def corps_image(nom, alt, extra=""):
    return f'<img src="/assets/photos/pose-{nom}.webp"{extra} alt="{alt}" width="630" height="1099" loading="lazy">'


def outil_posing():
    """L'entraîneur : une pose, 20 secondes, la suivante. Sans JavaScript : les poses de chaque catégorie, en photo."""
    listes = "".join(f'<ol class="fiche defile" data-v="{c}" tabindex="0" aria-label="Les poses en {n}">' + "".join(
        f'<li><div class="pose-vue">{corps_image(img, f"Leni, {n}, {t}")}</div><span>{t}</span></li>' for t, img in POSES[c]) + "</ol>" for c, n in CATS)
    return f"""<div class="choix entraine" data-posing>
{onglets("cat", CATS)}
<p class="petite aide">Entraîne-toi à tenir chaque pose. Sur scène, les juges prennent leur temps. L'écran passe tout seul à la suivante.</p>
<button type="button" class="btn clair" data-go>Lancer 20 secondes par pose</button>
<div class="chrono" hidden><p role="status"><b data-sec aria-hidden="true">20</b> <span data-pose></span></p><div class="ligne" aria-hidden="true"><i></i></div></div>
{listes}
</div>"""


# L'aperçu de l'app : mêmes écrans que la vraie, données inventées. Aucun élève, aucune photo.
REPAS = [("Flocons d'avoine, whey, banane", 35, 75, 10), ("Poulet, riz, courgettes", 50, 90, 12),
         ("Skyr, galettes de riz, amandes", 30, 55, 15), ("Dinde, pommes de terre, huile d'olive", 55, 60, 28)]
SERIES = [("60", "10"), ("60", "9"), ("60", "9")]
POIDS = [79.6, 79.3, 79.4, 78.9, 78.8, 78.5, 78.4]


def apercu_app():
    """Un téléphone à toucher : séance, nutrition, bilan, timeline. Sans JavaScript, tout se lit, seul le total ne bouge pas."""
    series = "".join(f'<label><span>{i}</span><b>{kg} kg</b><b>{rep}</b><input type="checkbox"{" checked" if i < 3 else ""} aria-label="Série {i} faite"><i></i></label>'
                     for i, (kg, rep) in enumerate(SERIES, 1))
    kcal = [4 * p + 4 * g + 9 * l for _, p, g, l in REPAS]
    faits, vise = REPAS[:2], sum(kcal)
    fait = sum(kcal[:2])
    macros = "".join(f'<div data-macro="{m}" data-vise="{sum(r[k] for r in REPAS)}">{n}<span><b>{sum(r[k] for r in faits)}</b> / {sum(r[k] for r in REPAS)} g</span>'
                     f'<div class="jauge" style="--p:{sum(r[k] for r in faits) / sum(r[k] for r in REPAS) * 100:.0f}%"></div></div>'
                     for k, (m, n) in enumerate((("p", "Protéines"), ("g", "Glucides"), ("l", "Lipides")), 1))
    repas = "".join(f'<label><input type="checkbox" data-p="{p}" data-g="{g}" data-l="{l}"{" checked" if i < 3 else ""}><i></i><span><b>Repas {i}</b>{nom}</span><small>{k} kcal</small></label>'
                    for i, ((nom, p, g, l), k) in enumerate(zip(REPAS, kcal), 1))
    pts = " ".join(f"{10 + i * 40},{12 + (79.6 - v) * 40:.0f}" for i, v in enumerate(POIDS))
    curseurs = "".join(f'<label><span>{n}</span><input type="range" min="1" max="5" value="{v}"><small><span>{a}</span><span>{b}</span></small></label>'
                       for n, v, a, b in (("Énergie", 4, "épuisé", "en forme"), ("Faim", 3, "faible", "forte")))
    return f"""<div class="appareil choix">
{onglets("ecran", [("seance", "Séance"), ("nutri", "Diète"), ("semaine", "Bilan"), ("ligne", "Timeline")])}
<div class="ecran">
<div class="fiche" data-v="seance"><h3>Séance</h3><div class="bloc"><p><b>Rowing assis, poulie</b>Dos. 3 × 8-10, repos 2 min</p>
<div class="note"><b>Correction de Leni</b>Beaucoup mieux. Garde le buste fixe et ralentis la descente.</div><div class="series">{series}</div></div>
<div class="bloc"><p><b>Tirage vertical, poulie</b>Dos. 3 × 8-10, repos 2 min</p></div></div>
<div class="fiche" data-v="nutri" data-repas="{vise}"><h3>Nutrition</h3><div class="bloc"><p class="kcal"><b data-kcal>{fait}</b> / {vise} kcal<span data-reste>{vise - fait} kcal restantes</span></p>
<div class="jauge" style="--p:{fait / vise * 100:.0f}%"></div><div class="macros">{macros}</div></div><div class="repas">{repas}</div></div>
<div class="fiche" data-v="semaine"><h3>Ma semaine</h3><div class="bloc"><p><b>{str(POIDS[-1]).replace(".", ",")} kg</b>1,2 kg de moins en 14 jours</p>
<svg viewBox="0 0 260 74" role="img" aria-label="Courbe de poids qui descend"><polyline points="{pts}"/></svg></div>
<div class="bloc curseurs">{curseurs}</div><div class="bloc video"><i></i><p><b>La réponse de Leni</b>En vidéo, sur ta semaine</p></div></div>
<div class="fiche" data-v="ligne"><h3>Timeline</h3><ol class="bloc temps"><li class="fait"><b>Construction</b>Terminée</li><li class="ici"><b>Sèche</b>Semaine 6 sur 20. Tu es ici</li><li><b>Dernières semaines</b>Recharge et peak week</li><li><b>Le show</b>Ta première compétition</li><li><b>Récupération</b>On remonte, sans se presser</li></ol></div>
</div></div>"""


DESIGN = {
    "/competitions-naturelles/": {
        "grand": "Le calendrier 2027",
        "accroche": "Touche un show : tu vois quand ta sèche doit commencer.",
        "corps": "{calendrier}", "avant": "D'où viennent ces dates",
        "faq_sans": [0, 1, 3],
    },
    "/federations/": {
        "grand": "Quelle fédération ?",
        "accroche": "Elles se disent toutes naturelles. Elles ne testent pas pareil.",
        "corps": """<section class="pas sombre colle"><fieldset class="choix">
<legend class="cache">Comparer les fédérations</legend>
""" + onglets("fed", [("wnbf", "WNBF"), ("npc", "NPC"), ("ncobb", "NCOBB"), ("afbbn", "AFBBN"), ("inba", "INBA")]) + """
<dl class="fiche tests" data-v="wnbf"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">10 ans</dd></div><div><dt>Comment</dt><dd>Polygraphe, urine</dd></div><div><dt>Qui</dt><dd>En France, tout le monde</dd></div><div><dt>Où</dt><dd>Bruxelles, Montargis et ailleurs</dd></div><a class="btn clair" href="/federations/wnbf/">Voir la WNBF</a></dl>
<dl class="fiche tests" data-v="npc"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">3 ans</dd></div><div><dt>Comment, en Europe</dt><dd>Urine ou sang</dd></div><div><dt>Qui</dt><dd>Surtout les vainqueurs</dd></div><div><dt>Où</dt><dd>Anvers et toute l'Europe</dd></div><a class="btn clair" href="/federations/npc-natural/">Voir la NPC Natural</a></dl>
<dl class="fiche tests" data-v="ncobb"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">Pas précisé</dd></div><div><dt>Comment</dt><dd>Labos accrédités AMA</dd></div><div><dt>Qui</dt><dd>Pas précisé</dd></div><div><dt>Où</dt><dd>Bredene</dd></div><a class="btn clair" href="/federations/ncobb/">Voir la NCOBB</a></dl>
<dl class="fiche tests" data-v="afbbn"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">Pas écrit</dd></div><div><dt>Amateurs</dt><dd>Contrôle en cas de doute</dd></div><div><dt>Pros</dt><dd>Contrôle obligatoire</dd></div><div><dt>Où</dt><dd>Watten, Montady</dd></div><a class="btn clair" href="/federations/afbbn/">Voir l'AFBBN</a></dl>
<dl class="fiche tests" data-v="inba"><div><dt>Sans stéroïdes depuis</dt><dd class="gros">Pas trouvé</dd></div><div><dt>Comment</dt><dd>Urine ou sang</dd></div><div><dt>Qui</dt><dd>Au hasard</dd></div><div><dt>Où</dt><dd>Dates 2027 à confirmer</dd></div><a class="btn clair" href="/federations/inba-pnba/">Voir l'INBA</a></dl>
</fieldset></section>""",
        "avant": "Le tableau complet, avec les sources", "retire": ["La page de chaque fédération"],
        "faq_sans": [2, 3],
    },
    "/federations/wnbf/": {
        "grand": "WNBF",
        "accroche": "C'est là que je concours. La plus longue durée sans produit que j'ai trouvée.",
        "faits": [("Sans stéroïdes depuis", "10 ans"), ("Tests", "Polygraphe, urine"), ("Licence", "69 €")],
        "corps": "{shows}", "retire": ["Quelles sont les prochaines dates ?"],
    },
    "/federations/npc-natural/": {
        "grand": "NPC Natural",
        "accroche": "La route vers la carte pro IFBB en naturel. En Europe, les règles ne sont pas celles des États-Unis.",
        "faits": [("Sans stéroïdes depuis", "3 ans"), ("Tests en Europe", "Urine ou sang"), ("Pour débuter", "True Novice")],
        "corps": "{shows}", "faq_sans": [0],
    },
    "/federations/ncobb/": {
        "grand": "NCOBB",
        "accroche": "Du naturel en Belgique depuis 1990, membre de Physique Mania.",
        "faits": [("Où", "Bredene"), ("Dès", "16 ans"), ("Pour débuter", "First Year")],
        "corps": "{shows}", "retire": ["Quelles sont les prochaines dates ?"], "faq_sans": [1, 2],
    },
    "/federations/afbbn/": {
        "grand": "AFBBN",
        "accroche": "La fédération française, avec Physique Mania. Chez les amateurs, pas de test pour tout le monde.",
        "faits": [("Amateurs", "Contrôle si doute"), ("Pros", "Contrôle obligatoire"), ("Pour débuter", "First Time")],
        "corps": "{shows}", "retire": ["Quelles sont les dates 2027 ?"], "faq_sans": [0],
    },
    "/federations/inba-pnba/": {
        "grand": "INBA / PNBA",
        "accroche": "L'amateur et la ligue pro. Chez nous, les infos sont rares : ne réserve rien avant leur confirmation.",
        "faits": [("Tests", "Urine ou sang"), ("Polygraphe", "Non"), ("Sanctions", "1 an à vie")],
        "corps": "{shows}", "faq_sans": [1, 2],
    },
    "/bodybuilding-naturel/": {
        "grand": "Le naturel, c'est quoi",
        "accroche": "Monter sur scène sans produit, et accepter d'être contrôlé.",
        "photo": ("salle", 1000, 1252, "Leni debout dans une salle de musculation", "50% 100%"),
        "faits": [("Sans stéroïdes, WNBF", "10 ans"), ("NPC", "3 ans")],
        "bouton": ("/federations/", "Comparer les fédérations"),
        "corps": """<section class="pas sombre"><h2>Ce que ça change</h2>
<div class="trois-faits"><p><b>Des années</b>pour construire, pas des mois.</p><p><b>16 à 30 semaines</b>pour sécher sans perdre ton muscle.</p><p><b>À armes égales</b>avec ceux d'à côté sur scène.</p></div></section>""",
        "retire": ["Par où commencer", "Ce que ça change pour toi"], "faq_sans": [1],
    },
    "/test-pret-competition/": {
        "grand": "Es-tu prêt ?",
        "accroche": "3 minutes de questions. Tu repars avec un verdict et une date réaliste.",
        "photo": ("scene-wnbf", 1000, 1300, "Leni Fauconnier sur la scène de la WNBF, en Men's Physique", "50% 0;--h:100vw"),
        "bouton": ("{app}/?source=site-test#scene", "Faire le test gratuit"),
        "corps": """<section class="pas sombre"><h2>Tu obtiens</h2>
<ul class="coches grandes"><li>Oui, oui mais, ou pas encore</li><li>Ta catégorie et ta fédération</li><li>Un show à ta portée</li><li>Ton plan pour y arriver</li></ul></section>""",
        "faq_sans": [1, 2], "sans_final": True,
    },
    "/accompagnement/": {
        "grand": "Le coaching",
        "accroche": "De la construction jusqu'à la scène, en naturel.",
        "photo": ("estrade", 1170, 1405, "Leni en double biceps de face sur une estrade rouge", "50% 24%"),
        "bouton": ("{app}/?source=site-accompagnement#scene", "Faire le test : es-tu prêt ?"),
        "corps": """<section class="pas sombre"><h2>Ce que tu as</h2>
<ul class="tuiles">
<li><b>Un plan à toi</b>Ton programme et ta diète, ajustés quand il faut.</li>
<li><b>Un bilan par semaine</b>Je te réponds en vidéo.</li>
<li><b>Tes vidéos corrigées</b>Tes exécutions et ton posing.</li>
<li><b>Des appels en prépa</b>On fait tes poses en direct. Toutes les 2 semaines, puis chaque semaine les 12 dernières.</li>
<li><b>Moi, sur WhatsApp</b>Réponse sous 24 h, 7 jours sur 7. En prépa, tu passes en priorité.</li>
<li><b>Ton app</b>Tout au même endroit. Essaie-la juste en dessous.</li>
</ul></section>
"""+ f"""<section class="pas app"><div><h2>Ton app</h2><p class="tete">Touche les onglets, coche un repas, valide une série.</p><p>Je la développe pour mes élèves, elle leur est réservée. Ici, les chiffres sont inventés.</p></div>
{apercu_app()}</section>
""" + """<section class="pas"><h2>Comment ça démarre</h2>
<ol class="etapes"><li><b>Le test</b>3 minutes, tu vois où tu en es.</li><li><b>L'appel</b>On voit si ça colle. Le prix, je te le donne là.</li><li><b>La timeline</b>La date, puis les grandes étapes.</li><li><b>6 mois</b>On avance par blocs, et on continue si tu veux.</li></ol>
<div class="oui-non"><div><h3>Pour toi si</h3><ul class="coches"><li>Tu veux monter sur scène en naturel</li><li>Tu suis ce que tu fais</li><li>Tu veux être accompagné</li></ul></div><div><h3>Pas pour toi si</h3><ul class="croix"><li>Tu prends des produits dopants</li><li>Tu veux un plan tout fait</li></ul></div></div></section>""",
        "retire": ["Par où commencer", "Pour qui c'est fait", "Pour qui ce n'est pas fait"], "faq_sans": [0, 2, 3],
    },
    "/a-propos/": {
        "grand": "Leni Fauconnier",
        "accroche": "21 ans, athlète naturel et coach.",
        "photo": ("trophee", 900, 893, "Leni avec son trophée et ses médailles", "50% 20%"),
        "bouton": ("{app}/?source=site-a-propos", "Réserver un appel"),
        "corps": """<section class="pas"><h2>Sur scène</h2><ul class="places">
<li><b>1er</b><span>Men's Physique Junior<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>1er</b><span>New Face, Men's Physique<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>3e</b><span>Men's Physique Open<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>4e</b><span>Junior Bodybuilding<small>WNBF Belgium 2024</small></span></li></ul>
<p>Formé EREPS niveau 4 et NASM. La saison 2027 est en préparation, et je suis pas mal de shows de près, parfois en backstage.</p></section>""",
        "retire": ["Mon parcours en compétition", "Ma formation"],
    },
    "/mentions-legales/": {"grand": "Mentions légales", "accroche": "Qui est derrière ce site, et ce qui se passe avec tes données.",
                           "ouvert": True, "sans_final": True},
    "/premiere-competition/categories/": {
        "grand": "Ta catégorie",
        "accroche": "Commence par celle qui te donne envie.",
        "corps": """<section class="pas sombre colle">""" + trio("""<div class="fiche" data-v="mp"><h3>Un V, une taille fine</h3><ul class="points"><li>Short de scène</li><li>4 quarts de tour</li><li>Pas de routine</li></ul></div>
<div class="fiche" data-v="cp"><h3>La ligne</h3><ul class="points"><li>Slip noir couvrant</li><li>5 poses imposées, 2 au choix</li><li>Routine de 60 s</li></ul></div>
<div class="fiche" data-v="bb"><h3>La masse</h3><ul class="points"><li>Slip échancré uni</li><li>9 poses imposées</li><li>Routine de 60 s</li></ul></div>
<p class="petite">Règles de la WNBF. Elles changent ailleurs.</p>""",
            "Touche un physique, tu vois ce qu'on y juge.") + """</section>
<section class="pas" id="femmes"><h2>Chez les femmes</h2>
<p class="tete">De la moins à la plus musclée. Les noms changent d'une fédération à l'autre.</p>
<fieldset class="choix"><legend class="cache">Choisir une fédération</legend>
""" + onglets("fem", [("wnbf", "WNBF"), ("npc", "NPC"), ("afbbn", "AFBBN")])
        + echelle("wnbf", ["Bikini", "Figure", "Fit Body", "Women's Bodybuilding"],
                  "Attention : la WNBF France range le Fit Body avant le Figure. Demande à la fédération de ton show.")
        + echelle("npc", ["Fit Model", "Bikini", "Wellness", "Figure", "Women's Physique", "Women's Bodybuilding"],
                  "Le Wellness est à part : c'est le bas du corps qui est plus développé.")
        + echelle("afbbn", ["Bikini", "Sport Model", "Fitness Model", "Figure", "Women Physique", "Miss Bodybuilding"],
                  "Il y a aussi le Wellness, avec un bas du corps plus développé. Même famille que la NCOBB : Physique Mania.")
        + "</fieldset></section>",
        "retire": ["Et chez les femmes ?"], "faq_sans": [1, 2],
    },
    "/premiere-competition/posing/": {
        "grand": "Ton posing",
        "accroche": "10 minutes par jour. Choisis ta catégorie, je te montre les poses.",
        "corps": '<section class="pas sombre colle">{outil_posing}</section>',
        "faq_sans": [0],
    },
    "/premiere-competition/budget/": {
        "grand": "Ton budget",
        "accroche": "Remplis ce que tu connais, le total se fait tout seul.",
        "corps": '<section class="pas sombre colle">{outil_budget}</section>',
        "faq_sans": [0],
        "retire": ["Qu'est-ce que je paie pour monter sur scène ?"],
    },
    "/premiere-competition/combien-de-temps/": {
        "grand": "Combien de temps ?",
        "accroche": "16 à 30 semaines de sèche. Voilà où tu te situes.",
        "corps": '<section class="pas sombre colle">{outil_depart}</section>\n<section class="pas" id="pret"><h2>Prêt à lancer ?</h2>'
                 + cases("pret", "Coche ce qui est vrai", [
                     "Je suis à 15 % au plus au-dessus de mon poids de scène",
                     "Je suis mes séances et ma diète depuis 2 à 3 mois",
                     "Ma dernière prépa est finie depuis 12 mois, ou c'est ma première",
                     "Mon rapport à la nourriture est sain",
                     "Mon budget est prévu",
                     "J'ai commencé le posing"]) + "<p>S'il t'en manque une, tu sais quoi régler d'abord.</p></section>",
        "retire": ["Et avant la sèche ?"],
    },
    "/premiere-competition/jour-j/": {
        "grand": "Le jour J",
        "accroche": "Le travail est fait. Tu suis le programme et tu kiffes.",
        "photo": ("coulisses", 900, 1200, "Leni de dos dans les coulisses d'un show, tan posé", "50% 68%"),
        "bouton": ("#sac", "Préparer mon sac"),
        "corps": """<section class="pas sombre"><h2>Ta journée</h2>
<ol class="frise-jour"><li><b>Enregistrement</b>Tes papiers, ta tenue, ton numéro.</li><li><b>Pesée ou mesure</b>Selon ta catégorie.</li><li><b>Tan</b>Souvent une couche la veille, une le jour même.</li><li><b>Échauffement</b>30 minutes avant de monter.</li><li><b>Préjugement</b>Quarts de tour et poses, en ligne.</li><li><b>Finales</b>Ton passage, puis les résultats.</li></ol>
<p class="petite">Les horaires bougent presque toujours : arrive tôt. Le contrôle antidopage tombe avant, pendant ou après, selon la fédération.</p></section>
<section class="pas" id="sac"><h2>Ton sac</h2><div class="sac">"""
                 + cases("scene", "Pour la scène", ["Ma tenue, et une de rechange", "Mes papiers et ma licence", "Ma musique", "Mes élastiques", "Le shine, si c'est accepté"])
                 + cases("manger", "Pour manger", ["Mes repas pesés", "Couverts et sel", "Une petite balance", "De l'eau"])
                 + cases("attendre", "Pour attendre", ["Des vêtements noirs et amples", "Des claquettes", "Tapis, coussin, couverture", "Serviettes et lingettes", "Un chargeur"])
                 + "</div></section>",
        "retire": ["Dans quel ordre se passe la journée ?", "Qu'est-ce que je mets dans mon sac ?"],
    },
}


def applique(pages):
    for p in pages:
        d = DESIGN.get(p["path"])
        if not d:
            continue
        p["design"], p["updated"] = d, max(p["updated"], "2026-12-25")
        if d.get("faq_sans"):
            p["faq"] = [q for i, q in enumerate(p["faq"]) if i not in d["faq_sans"]]
