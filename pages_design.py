# Le dessin de toutes les pages sauf l'accueil et la première compète (25/12/2026).
# Le texte complet reste dans pages.py et pages_phase2.py : ici on décide ce qui se voit d'abord.
# Chaque page : "grand" (titre affiché), "accroche" (une phrase), puis au choix "faits", "photo", "bouton" (et "bouton2", le second, à côté) et
# "photo" : (nom, largeur, hauteur, texte alternatif, cadrage). Le cadrage est celui de l'ordinateur ; "--tel:x y" ajoute celui du téléphone,
# où la photo peut devenir une bande courte : y = la hauteur du visage dans la photo, pour qu'il reste visible.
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
         "cp": [("Double biceps de face, asymétrique", "cp-double"), ("Side chest, poings sur la hanche", "cp-cote"), ("Side triceps", "cp-triceps"),
                ("Double biceps de dos, une main ouverte", "cp-dos"), ("Abdos et cuisses", "cp-abdos"), ("Au choix : le vacuum", "cp-vacuum")],
         "bb": [("Double biceps de face", "bb-double"), ("Front lat spread", "bb-lat"), ("Side chest", "bb-cote"), ("Side triceps", "bb-triceps"),
                ("Double biceps de dos", "bb-dos"), ("Back lat spread", "bb-lat-dos"), ("Abdos et cuisses", "bb-abdos"),
                ("Most muscular, mains sur les hanches", "bb-hanches"), ("Most muscular, version crab", "bb-crab")]}
CATS = [("mp", "Men's Physique"), ("cp", "Classic"), ("bb", "Bodybuilding")]


def vue(nom, alt, legende, w=900, h=1200, petit=480):
    """Une photo du parcours (page Qui je suis) : vignette 3:4 et sa légende dessous."""
    return (f'<figure><img src="/assets/photos/{nom}-{w}.webp" srcset="/assets/photos/{nom}-{petit}.webp {petit}w, /assets/photos/{nom}-{w}.webp {w}w" '
            f'sizes="(max-width:800px) 45vw, 290px" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{legende}</figcaption></figure>')


def vues(*photos):
    return '<div class="vues">' + "".join(vue(*p) for p in photos) + "</div>"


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


# L'aperçu de l'app : les mêmes écrans que la vraie (outils/app-lf/CAHIER-DES-CHARGES.md, partie 3), avec des chiffres d'exemple.
# Aucun élève, aucune photo. Quand un de ces écrans change dans l'app, on le reporte ici (pilotage/procedures/site-tenir-a-jour.md).
SERIES = [("E1", "", "≈ 35", "", ""), ("E2", "", "≈ 52,5", "", ""),
          ("1", "67,5 × 9", "70", "9", "1"), ("2", "67,5 × 8", "70", "8", "1"), ("3", "67,5 × 8", "70", "8-10", "")]
REPAS = [("Repas 1", [("80 g", "Flocons d'avoine", 11, 47, 6), ("30 g", "Whey", 24, 2, 2), ("1", "Banane", 1, 27, 0)]),
         ("Repas 2", [("150 g", "Blanc de poulet", 35, 0, 3), ("90 g", "Riz basmati, cru", 7, 70, 1), ("10 g", "Huile d'olive", 0, 0, 10)])]
JOURS = {"on": (170, 315, 60), "off": (170, 240, 60)}
POIDS = [79.6, 79.3, 79.4, 78.9, 78.8, 78.5, 78.4]
MISSIONS = [("Poser ta fédération, ta catégorie et ton show", 1), ("Commencer le posing", 1), ("Prendre ta licence", 0),
            ("T'inscrire au show", 0), ("Commander ta tenue de scène et l'essayer", 0)]
TOUT_APP = [("À l'entraînement", ["Charge, reps et RIR à chaque série, à côté de ta perf de la fois d'avant dans la même salle.",
                                 "Tes séries d'échauffement, calculées sur ta charge du jour.",
                                 "Tes réglages machine par machine, gardés d'une séance à l'autre.",
                                 "Le chrono de repos, qui part quand tu valides ta série.",
                                 "Unilatéral, superset, rest-pause, exercice de remplacement.",
                                 "Tu filmes une série, je te corrige en vidéo ou par écrit. La correction reste sur l'exercice."]),
            ("Dans l'assiette", ["Tes calories et tes macros du jour, en jour ON comme en jour OFF.",
                                "Ton journal repas par repas : recherche, code-barres ou photo du repas.",
                                "Tes compléments à cocher.",
                                "En prépa, des calories qui suivent tes séances."]),
            ("Chaque semaine", ["Ta pesée du jour et ta moyenne sur 7 jours.",
                                "Tes pas et ton sommeil, qui remontent tout seuls d'Apple Santé si tu le veux.",
                                "Ton bilan : énergie, faim, sommeil, stress, digestion, mensurations, photos pose par pose.",
                                "Ma réponse en vidéo, et tous tes bilans d'avant."]),
            ("Jusqu'à la scène", ["Le compte à rebours jusqu'au jour J.",
                                 "Tes missions datées : licence, inscription, tenue, tan, sac de scène.",
                                 "Tes tests de recharge, puis ta peak week."]),
            ("Avec moi", ["La messagerie : texte, photo, vocal.",
                          "La formation, dont la partie « Préparer ta compétition »."])]
CAM = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="12" height="10" rx="2"/><path d="m15 11 6-3v8l-6-3"/></svg>'


def tout_app():
    """La liste entière, repliée sous le téléphone : c'est aussi elle que lisent les moteurs et les IA."""
    return '<details class="tout"><summary>Tout ce que l\'app suit</summary>' + "".join(
        f"<h3>{t}</h3><ul>" + "".join(f"<li>{x}</li>" for x in l) + "</ul>" for t, l in TOUT_APP) + "</details>"


def apercu_app():
    """Un téléphone à toucher : séance, nutrition, bilan, prépa. Sans JavaScript tout se lit ; seuls les totaux et le chrono ne bougent pas."""
    def ligne(s, prec, kg, rep, rir):
        if s[0] == "E":
            return f'<p class="ech"><span>{s}</span><span>–</span><span>{kg}</span><span></span><span></span><span></span></p>'
        if s == "1":
            return f'<p class="faite"><span>{s}{CAM}</span><span>{prec}</span><b>{kg}</b><b>{rep}</b><span>{rir}</span><i></i></p>'
        if s == "2":
            return (f'<label><span>{s}</span><span>{prec}</span><b>{kg}</b><b>{rep}</b><span>{rir}</span>'
                    f'<input type="checkbox" data-serie aria-label="Série 2 faite, lancer le repos"><i></i></label>')
        return f'<p><span>{s}</span><span>{prec}</span><b class="vide">{kg}</b><b class="vide">{rep}</b><span class="vide">+</span><i></i></p>'
    series = "".join(ligne(*x) for x in SERIES)

    def repas(nom, plats, faits):
        return f'<p class="rt"><b>{nom}</b></p>' + "".join(
            f'<label><input type="checkbox" data-p="{p}" data-g="{g}" data-l="{l}"{" checked" if faits else ""}><i></i><span><b>{q}</b>{n}</span></label>'
            for q, n, p, g, l in plats)
    mange = REPAS[0][1]
    pris = [sum(x[k] for x in mange) for k in (2, 3, 4)]
    p0, g0, l0 = JOURS["on"]
    vise, fait = 4 * p0 + 4 * g0 + 9 * l0, 4 * pris[0] + 4 * pris[1] + 9 * pris[2]
    macros = "".join(f'<div data-macro="{m}">{n}<span><b>{v}</b> / <em>{c}</em> g</span><div class="jauge" style="--p:{v / c * 100:.0f}%"></div></div>'
                     for m, n, v, c in zip("pgl", ("Protéines", "Glucides", "Lipides"), pris, JOURS["on"]))
    jours = "".join(f'<li{" class=ici" if i == 3 else ""}>{j}<small>{"OFF" if i in (2, 6) else "ON"}</small></li>' for i, j in enumerate("LMMJVSD"))
    cibles = " ".join(f'data-{k}="{p},{g},{l}"' for k, (p, g, l) in JOURS.items())
    pts = " ".join(f"{10 + i * 40},{12 + (79.6 - v) * 40:.0f}" for i, v in enumerate(POIDS))
    curseurs = "".join(f'<label><span>{n}</span><input type="range" min="1" max="5" value="{v}"><small><span>{a}</span><span>{b}</span></small></label>'
                       for n, v, a, b in (("Énergie, jours ON", 4, "épuisé", "en pleine forme"), ("Faim, jours OFF", 3, "faible", "forte")))
    missions = "".join(f'<label><input type="checkbox"{" checked" if f else ""}><i></i><span>{t}</span></label>' for t, f in MISSIONS)
    return f"""<div class="appareil choix">
{onglets("ecran", [("seance", "Séance"), ("nutri", "Nutrition"), ("semaine", "Bilan"), ("prepa", "Prépa")])}
<div class="ecran">
<div class="fiche" data-v="seance"><p class="haut"><b>Pull</b><span>Ta salle</span><em>Échauffement</em></p>
<div class="bloc exo"><p class="titre"><i>1</i><b>Tirage vertical - Poulie</b><span>Dos · 3 × 8-10 · RIR 1 · repos 2 min</span></p>
<div class="note"><b>Correction de Leni</b>Beaucoup mieux. Buste fixe, tire avec les coudes et ralentis la remontée.</div>
<p class="regl"><b>Réglages</b>Siège 4 · Poignée neutre</p>
<div class="series"><p class="tetes"><span>S</span><span>Préc.</span><span>kg</span><span>Rép.</span><span>RIR</span><span></span></p>{series}</div>
<p class="repos" data-repos="120" role="status">Repos <b>2:00</b></p></div>
<div class="bloc exo"><p class="titre"><i>2</i><b>Rowing assis - Poulie</b><span>Dos · 3 × 8-10 · RIR 1 · repos 2 min</span></p></div></div>
<div class="fiche" data-v="nutri" data-repas {cibles}><ol class="jours" aria-label="Ta semaine, jours ON et OFF">{jours}</ol>
<div class="bloc"><p class="kcal"><b data-kcal>{fait}</b> / <em data-vise>{vise}</em> kcal<span data-reste>{vise - fait} kcal restantes</span></p>
<div class="jauge" style="--p:{fait / vise * 100:.0f}%"></div><div class="macros">{macros}</div></div>
<div class="onglets onoff"><label><input type="radio" name="jour" value="on" checked>Jour ON</label><label><input type="radio" name="jour" value="off">Jour OFF</label></div>
<div class="repas">{repas(*REPAS[0], True)}{repas(*REPAS[1], False)}</div></div>
<div class="fiche" data-v="semaine"><div class="bloc"><p><b>{str(POIDS[-1]).replace(".", ",")} kg</b>La moyenne de tes pesées. 0,6 kg de moins en 7 jours.</p>
<svg viewBox="0 0 260 74" role="img" aria-label="Courbe de poids qui descend"><polyline points="{pts}"/></svg></div>
<ul class="bloc trois"><li>Pas par jour<b>9 800</b></li><li>Sommeil<b>7 h 20</b></li><li>Tour de taille<b>78 cm</b></li><li>Séances<b>5 sur 5</b></li><li>Diète suivie<b>94 %</b></li><li>Photos<b>4 poses</b></li></ul>
<div class="bloc curseurs">{curseurs}</div><div class="bloc video"><i></i><p><b>La réponse de Leni</b>En vidéo, sur ta semaine</p></div></div>
<div class="fiche" data-v="prepa"><div class="bloc"><p class="sur">Athlète · J-112</p><p><b>Ta compétition</b>Dans 16 semaines. Tu passes en priorité : bilans, réponses, corrections.</p>
<ol class="phases"><li class="ici">Sèche</li><li>Peak week</li><li>Jour J</li><li>Reverse</li></ol></div>
<div class="bloc missions" data-missions><p class="sur">Missions prépa · <span data-n>2</span>/5</p>{missions}<p class="apres">À venir : 16 autres, du tan au sac de scène.</p></div>
<div class="bloc"><p><b>Tests de recharge</b>Tes essais, photos côte à côte, avant la peak week.</p></div></div>
</div></div>"""


# Offre scène 2027 (formule A validée par Leni les 16 et 24/11/2026, oui pour l'écrire sur le site le 27/12/2026, sans le prix du coaching).
# Règle du 03/12/2026 : tout texte qui en parle dit que l'accompagnement est payant, que le remboursement est pour ses élèves
# et que le prix se donne en appel. « Je rembourse » ne s'écrit jamais seul. Jamais « 16 semaines » : le suivi va par blocs de 6 mois.
# Source : /mnt/project-files/acquisition/offre-scene-2027/ (malentendu du 03/12, avenant). La phrase reprend celle de la page du test.
# Les conditions sont celles de l'avenant v3 (« Go l'avenant » de Leni, 30/11/2026), toutes ensemble : si l'avenant change, cette liste change.
# Une condition du contrat absente d'ici serait une offre publique incomplète : ne pas en retirer pour raccourcir.
SCENE_2027 = """<section class="pas sombre" id="scene-2027"><h2>Sur scène en 2027</h2>
<p class="tete">Le prix de la compète ne doit pas être la raison qui t'empêche de monter.</p>
<p>Si tu démarres mon accompagnement (payant, le prix se voit en appel) et que tu montes sur scène en 2027 dans une fédération naturelle testée, je te rembourse tes frais de compète : licence, inscription, test antidopage et tan. Jusqu'à 400 €, sur reçus, après la scène. Le trajet, l'hôtel et la tenue restent pour toi.</p>
<h3>Les conditions</h3>
<ul class="points"><li>Réservé à mes élèves : le coaching reste payant</li>
<li>Une compète par élève en 2027, choisie ensemble au départ</li>
<li>On la prépare ensemble jusqu'à la scène : tu suis ton plan et tu envoies au moins 9 bilans sur 10</li>
<li>Tes paiements sont à jour et tu réussis le contrôle antidopage</li>
<li>Après la scène, on tourne un témoignage vidéo : tu y dis ce que tu penses vraiment</li>
<li>Pas de scène, pas de remboursement, quelle que soit la raison</li>
<li>Tout est écrit dans ton contrat, tu le lis avant de signer</li></ul></section>"""
SCENE_2027_BUDGET = """<p class="petite scene27">Pour mes élèves qui montent sur scène en 2027, je rembourse l'inscription, le tan, la licence et le test antidopage, jusqu'à 400 €, sur reçus après la scène. Pas le trajet, l'hôtel ni la tenue. Mon accompagnement, lui, est payant, et le prix se voit en appel. <a href="/accompagnement/#scene-2027">Voir les conditions</a></p>"""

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
        "photo": ("salle", 1000, 1252, "Leni debout dans une salle de musculation", "50% 100%;--tel:50% 37%"),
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
        "bouton": ("{app}/?source=site-accompagnement#scene", "Faire le test"),
        "bouton2": ("{app}/?source=site-accompagnement#appel", "Réserver un appel"),
        "corps": """<section class="pas sombre"><h2>Ce que tu as</h2>
<ul class="tuiles">
<li><b>Un plan à toi</b>Ton programme et ta diète, ajustés quand il faut.</li>
<li><b>Un bilan par semaine</b>Je te réponds en vidéo.</li>
<li><b>Tes vidéos corrigées</b>Tes exécutions et ton posing.</li>
<li><b>Des appels en prépa</b>On fait tes poses en direct. Toutes les 2 semaines, puis chaque semaine les 12 dernières.</li>
<li><b>Moi, sur WhatsApp</b>Réponse sous 24 h, 7 jours sur 7. En prépa, tu passes en priorité.</li>
<li><b>Ton app</b>Tout au même endroit. Essaie-la juste en dessous.</li>
</ul></section>
"""+ f"""<section class="pas app"><div><h2>Ton app</h2><p class="tete">Ce que tu notes, je le vois.</p><p>Valide la série, coche un aliment, passe en jour OFF. Je la développe pour mes élèves, elle leur est réservée. Ici, les chiffres sont des exemples.</p></div>
{apercu_app()}
{tout_app()}</section>
""" + """<section class="pas"><h2>Comment ça démarre</h2>
<ol class="etapes"><li><b>Le test</b>3 minutes, tu vois où tu en es.</li><li><b>L'appel</b>On voit si ça colle. Le prix, je te le donne là.</li><li><b>La timeline</b>La date, puis les grandes étapes.</li><li><b>6 mois</b>On avance par blocs, et on continue si tu veux.</li></ol>
<div class="oui-non"><div><h3>Pour toi si</h3><ul class="coches"><li>Tu veux monter sur scène en naturel</li><li>Tu suis ce que tu fais</li><li>Tu veux être accompagné</li></ul></div><div><h3>Pas pour toi si</h3><ul class="croix"><li>Tu prends des produits dopants</li><li>Tu veux un plan tout fait</li></ul></div></div></section>
""" + SCENE_2027,
        "retire": ["Par où commencer", "Pour qui c'est fait", "Pour qui ce n'est pas fait"], "faq_sans": [0, 2, 3],
    },
    "/a-propos/": {
        "grand": "Leni Fauconnier",
        "accroche": "21 ans, athlète naturel et coach.",
        "photo": ("trophee", 900, 893, "Leni avec son trophée et ses médailles", "50% 20%"),
        "bouton": ("{app}/?source=site-a-propos#appel", "Réserver un appel"),
        # Le parcours : seulement les faits donnés par Leni le 23/12/2026 (contenu/histoire-leni/REPONSES-LENI-2026-12-23.md), rien sur sa santé.
        # Photos de débuts et shows vus de près : donnés par Leni le 26/12/2026 (ses mots et les dates des photos, rien d'ajouté).
        # Fichiers de départ et recadrages : dossier partagé, acquisition/site-thelfmethod/2026-12-26-photos-debuts-leni/.
        "corps": """<section class="pas sombre"><h2>D'où je viens</h2>
<ol class="etapes dates">
<li><b>16 ans</b>La salle, dès que j'ai pu y aller seul. J'y ai pris goût.""" + vues(
            ("debuts-2021", "Leni à 16 ans, torse nu sur un chemin pavé, en août 2021", "Août 2021")) + """</li>
<li><b>17 ans</b>""" + vues(
            ("debuts-2022-salle", "Leni à 17 ans à la salle, en débardeur noir, en mars 2022", "Mars 2022, à la salle"),
            ("debuts-2022-plage", "Leni à 17 ans, torse nu sur la plage, en août 2022", "Août 2022")) + """</li>
<li><b>2023</b>Une compète de powerlifting. 4e en moins de 74 kg.""" + vues(
            # Photo du photographe KURO X CORP (17/09/2023) : sa signature reste dans l'image et son nom s'écrit dessous.
            ("debuts-2023-power", "Leni à 18 ans au soulevé de terre, en compétition de powerlifting, le 17 septembre 2023",
             "Soulevé de terre, en septembre. Photo : KURO X CORP")) + """<span class="puis">Le 4 octobre, mon premier vrai posing.</span>""" + vues(
            ("debuts-2023-face", "Leni à 18 ans en double biceps de face, son premier posing, le 4 octobre 2023", "Double biceps de face"),
            ("debuts-2023-cote", "Leni à 18 ans en side chest, le 4 octobre 2023", "Side chest")) + """</li>
<li><b>2024</b>Ma première prépa : 6 mois, 15 kilos perdus, sans rien connaître au bodybuilding. 4e en junior à la WNBF Belgium.""" + vues(
            ("scene-wnbf", "Leni sur la scène de la WNBF Belgium en 2024, en Men's Physique", "Sur scène, à la WNBF Belgium", 1000, 1300, 640)) + """</li>
<li><b>2025</b>La Cornetto Cup, où je viens pour performer. Deux premières places.""" + vues(
            # Deux images petites du 10 mai 2025 (une de la vidéo de l'overall, une prise depuis le public) : cadrées sur lui, agrandies, rien de redessiné.
            ("scene-cornetto-2025", "Leni à 20 ans en pose sur la scène de la Cornetto Cup, le 10 mai 2025", "Sur scène, à la Cornetto Cup"),
            ("scene-cornetto-2025-medaille", "Leni à 20 ans sur la scène de la Cornetto Cup, souriant, une médaille autour du cou",
             "La médaille au cou")) + """</li>
<li><b>Aujourd'hui</b>J'ai arrêté la kiné pour coacher. Je prépare ma saison 2027, et mes élèves leur première scène.</li>
</ol></section>
<section class="pas"><h2>Sur scène</h2><ul class="places">
<li><b>1er</b><span>Men's Physique Junior<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>1er</b><span>New Face, Men's Physique<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>3e</b><span>Men's Physique Open<small>Cornetto Cup 2025, BIFBB</small></span></li>
<li><b>4e</b><span>Junior Bodybuilding<small>WNBF Belgium 2024</small></span></li></ul>
<p>Formé EREPS niveau 4 et NASM. La saison 2027 est en préparation.</p>
<h3>Les shows que j'ai vus de près</h3>
<p>Parfois en backstage.</p>
<ul class="vus">
<li>WNBF Belgium</li>
<li>NPC Benelux, à Anvers</li>
<li>BIFBB : la Cornetto Cup et le championnat de Belgique 2026</li>
<li>IFBB Pro League : le pro show de Lille</li>
<li>Les compétitions de la FIBO, à Cologne</li>
</ul></section>""",
        "retire": ["Mon parcours en compétition", "Ma formation"],
    },
    "/mentions-legales/": {"grand": "Mentions légales", "accroche": "Qui est derrière ce site, et ce qui se passe avec tes données.",
                           "ouvert": True, "sans_final": True},
    "/premiere-competition/categories/": {
        "grand": "Ta catégorie",
        "accroche": "Commence par celle qui te donne envie.",
        "corps": """<section class="pas sombre colle">""" + trio("""<div class="fiche" data-v="mp"><h3>Un V, une taille fine</h3><ul class="points"><li>Short de scène, au-dessus du genou</li><li>4 quarts de tour</li><li>30 secondes seul, pas de routine</li><li>La note : 2 rounds, physique puis présentation</li></ul></div>
<div class="fiche" data-v="cp"><h3>La ligne</h3><ul class="points"><li>Slip noir uni, plus couvrant</li><li>5 poses imposées, 2 au choix</li><li>Routine de 60 s</li><li>La note : symétrie 50 %, muscle 25 %, présentation 25 %</li></ul></div>
<div class="fiche" data-v="bb"><h3>La masse</h3><ul class="points"><li>Slip de posing en V, uni</li><li>9 poses imposées</li><li>Routine de 60 s</li><li>La note : symétrie 50 %, muscle et condition 50 %</li></ul></div>
<p class="petite">Règles de la WNBF. Elles changent ailleurs.</p>""",
            "Touche un physique, tu vois ce qu'on y juge.") + """</section>
<section class="pas" id="femmes"><h2>Chez les femmes</h2>
<p class="tete">De la moins à la plus musclée. Les noms changent d'une fédération à l'autre.</p>
<fieldset class="choix"><legend class="cache">Choisir une fédération</legend>
""" + onglets("fem", [("wnbf", "WNBF"), ("npc", "NPC"), ("afbbn", "AFBBN")])
        + echelle("wnbf", ["Bikini", "Figure", "Fit Body", "Women's Bodybuilding"],
                  "Attention : la WNBF France range le Fit Body avant le Figure. Demande à la fédération de ton show. Pour 2027, le site mondial annonce aussi le Fitness Model, en dessous du Bikini. Ses critères complets ne sont pas encore publiés.")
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
        "corps": '<section class="pas sombre colle">{outil_budget}' + SCENE_2027_BUDGET + '</section>',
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
        "photo": ("coulisses", 900, 1200, "Leni de dos dans les coulisses d'un show, tan posé", "50% 68%;--tel:50% 35%"),
        "bouton": ("#sac", "Préparer mon sac"),
        "corps": """<section class="pas sombre"><h2>Ta journée</h2>
<ol class="frise-jour"><li><b>Enregistrement</b>Tes papiers, ta tenue, ton numéro.</li><li><b>Pesée ou mesure</b>Selon ta catégorie.</li><li><b>Tan</b>Souvent une couche la veille, une le jour même.</li><li><b>Échauffement</b>30 minutes avant de monter.</li><li><b>Préjugement</b>Quarts de tour et poses, en ligne.</li><li><b>Finales</b>Ton passage, puis les résultats.</li></ol>
<p class="petite">Les horaires bougent presque toujours : arrive tôt. Selon le show, préjugement et finales sont séparés ou s'enchaînent. Le contrôle antidopage tombe avant, pendant ou après, selon la fédération.</p></section>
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
