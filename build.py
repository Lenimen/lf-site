#!/usr/bin/env python3
"""Génère le site statique thelfmethod.com dans _site/.

Une seule source pour les dates : data/calendrier.json (copie filtrée du fichier
calendrier-competitions-naturelles.json du projet LF). Les textes sont dans pages.py.
Lancer : python3 build.py   (aucune dépendance)
"""
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil

import pages
import pages_design

SITE = "https://thelfmethod.com"
APP = "https://app.thelfmethod.com"
OUT = "_site"
BING = "99DC41A1844B9AD6A98A8C8E7C26E045"  # code public de Bing Webmaster, à garder pour rester vérifié
INDEXNOW = "0e0616f093dcbc138729956df0c03b57"  # clé publique : prouve à Bing que le site est à nous (voir controle.py)
TODAY = dt.date.today().isoformat()


_EMPREINTES = {}


def empreinte(fichier):
    """Huit signes tirés du contenu du fichier, collés à son adresse dans les pages.
    Un navigateur garde la feuille de style 10 minutes (réglage de GitHub Pages). Sans ces signes, une page mise à jour
    pouvait s'afficher avec l'ancienne feuille : des photos sans leur cadre, larges de 900 points sur un téléphone.
    L'adresse change dès que le fichier change, donc la nouvelle page charge toujours sa feuille. Rien à tenir à la main."""
    if fichier not in _EMPREINTES:
        _EMPREINTES[fichier] = hashlib.sha256(open(fichier, "rb").read()).hexdigest()[:8]
    return _EMPREINTES[fichier]


ICONES = {  # icônes au trait, même famille que l'app
    "date": '<rect x="4" y="5.5" width="16" height="14.5" rx="3"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
    "podium": '<path d="M9 20V9h6v11M3.5 20v-6H9M15 12.5h5.5V20M2.5 20h19"/><path d="M12 3.2v2.6"/>',
    "ecu": '<path d="M12 3.5 5 6v5.5c0 4.3 2.9 7.400 7 9 4.100-1.600 7-4.700 7-9V6z"/><path d="m9 12 2.200 2.200L15.200 10"/>',
    "bulle": '<path d="M20 11.500a7.500 7.500 0 0 1-11 6.600L4.500 19.500 6 15.300A7.500 7.500 0 1 1 20 11.500z"/>',
    "fleche": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def ic(nom):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONES[nom]}</svg>'


MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]

# Les comptes de Leni : la même liste sert au pied de page et aux données lues par les moteurs (sameAs).
RESEAUX = ["https://www.instagram.com/leni_fit_/", "https://www.youtube.com/@lenifit", "https://www.tiktok.com/@leni_fit_"]

PERSON = {
    "@type": "Person", "@id": SITE + "/#leni", "name": "Leni Fauconnier",
    "jobTitle": "Coach en bodybuilding naturel", "url": SITE + "/a-propos/",
    "description": "Athlète naturel et coach en ligne en bodybuilding, spécialisé dans la préparation à la première compétition (Belgique, France).",
    "knowsAbout": ["Bodybuilding naturel", "Préparation à la compétition", "Posing", "Nutrition de sèche"],
    "image": SITE + "/assets/leni-profil.jpg",
    "sameAs": RESEAUX,
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n} for n in ("EREPS niveau 4", "NASM")],
    "worksFor": {"@id": SITE + "/#org"},
}
ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": "LF Coaching",
    "url": SITE + "/", "logo": SITE + "/assets/icon-192.png", "email": "leni@thelfmethod.com",
    "description": "Coaching en ligne en bodybuilding naturel : programme, nutrition, bilans vidéo et posing, jusqu'à la première compétition.",
    "sameAs": RESEAUX,
    "founder": {"@id": SITE + "/#leni"},
    "areaServed": ["BE", "FR"],
}


def esc(s):
    return html.escape(str(s or ""), quote=True)


def date_fr(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MOIS[int(m) - 1]} {y}"


def show_dates(s):
    p = (s.get("precision_date") or "").lower()
    a, b = s["date_debut"], s.get("date_fin") or s["date_debut"]
    y, m, _ = a.split("-")
    if p.startswith("mois"):
        return f"{MOIS[int(m) - 1]} {y} (jour à venir)"
    txt = date_fr(a) if a == b else (
        f"{int(a[8:])}-{int(b[8:])} {MOIS[int(m) - 1]} {y}" if a[:7] == b[:7] else f"{date_fr(a)} au {date_fr(b)}")
    if p.startswith("approx"):
        txt += " (approximative)"
    return txt


def by_path(path):
    return next(p for p in pages.PAGES if p["path"] == path)


def confirmed(s):
    return s["statut_information"] == "verifie_source_officielle"


def layout(page, body, jsonld):
    path = page["path"]
    url = SITE + path
    trail = [("Accueil", "/")]
    if page.get("parent"):
        trail.append((by_path(page["parent"])["nav"], page["parent"]))
    if path != "/":
        trail.append((page["nav"], path))
    crumbs = [{"@type": "ListItem", "position": i, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail, 1)]
    graph = [ORG, PERSON,
             {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "LF Coaching",
              "inLanguage": "fr", "publisher": {"@id": SITE + "/#org"}},
             {"@type": "BreadcrumbList", "itemListElement": crumbs}] + jsonld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(
        f'<a href="{p["path"]}"{" aria-current=page" if p["path"] in (path, page.get("parent")) else ""}>{ic(p["icone"])}<span>{esc(p["menu"])}</span></a>'
        for p in pages.PAGES if p.get("menu"))
    src = path.strip("/").replace("/", "-") or "accueil"
    pied = "".join(f'<a href="{p["path"]}">{esc(p["nav"])}</a>' for p in pages.PAGES if p["path"] != "/" and not p.get("parent"))
    adresse = '<meta name="robots" content="noindex">' if page.get("noindex") else f'<link rel="canonical" href="{url}">'
    bing = f'<meta name="msvalidate.01" content="{BING}">\n' if page["path"] == "/" else ""
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["description"])}">
{adresse}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_BE">
<meta property="og:site_name" content="LF Coaching">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/partage.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#192E33">
{bing}<link rel="icon" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={empreinte('assets/style.css')}">
<script type="application/ld+json">{ld}</script>
<script src="/assets/mesure.js" defer></script>
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="top"><a class="brand" href="/"><img src="/assets/logo-creme.png" alt="" width="32" height="32">LF Coaching</a>
<nav aria-label="Menu">{nav}</nav>
<a class="btn clair petit-btn" href="{APP}/?source=site-{src}#scene">Fais le test</a></header>
<main id="contenu"{'' if page.get("pleine") or page.get("design") else ' class="texte"'}>
{body}
</main>
<footer><div>
<nav aria-label="Toutes les pages"><a href="/">Accueil</a>{pied}<a href="https://www.instagram.com/leni_fit_/" rel="me">Instagram</a><a href="https://www.youtube.com/@lenifit" rel="me">YouTube</a><a href="https://www.tiktok.com/@leni_fit_" rel="me">TikTok</a><a href="{APP}/?source=site-pied">L'app LF</a></nav>
<p>LF Coaching · Leni Fauconnier · coaching en ligne en bodybuilding naturel (Belgique, France)</p>
<p class="small">Page mise à jour le {date_fr(page.get("updated", TODAY))}. Les informations sur les fédérations et les dates peuvent changer : vérifie toujours sur le site de la fédération avant de t'inscrire.</p>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def semaines(iso):
    return (dt.date.fromisoformat(iso) - dt.date.today()).days / 7


ZONES = {"Belgique": "be", "France": "fr"}
SANS_DATE = json.load(open(os.path.join("data", "sans-date.json"), encoding="utf-8"))


def show_html(s, feds):
    """Un show : la ligne se lit seule, on l'ouvre pour voir la frise de prépa (30 à 16 semaines avant)."""
    y, m, j = s["date_debut"].split("-")
    precis = not (s.get("precision_date") or "").lower().startswith(("mois", "approx"))
    fed = (feds.get(s["federation_id"], {}).get("nom") or s["federation_id"]).split(" (")[0].split(" – ")[0]
    lieu = ", ".join(dict.fromkeys(x for x in ((s.get("ville") or "").split(" (")[0].replace("Antwerpen", "Anvers"), s["pays"]) if x))
    t = semaines(s["date_debut"])
    d = dt.date.fromisoformat(s["date_debut"])
    if precis:
        n = {k: d - dt.timedelta(weeks=k) for k in (30, 16)}
        pas = "".join(f'<li{" class=passe" if x < dt.date.today() else ""} data-j="{x.isoformat()}"><span>{t_}</span><b>{date_fr(x.isoformat())}</b></li>'
                      for t_, x in (("Début de sèche, au plus tôt", n[30]), ("Au plus tard", n[16]), ("Le show", d)))
        frise = (f'<p class="compte"><b data-reste>{max(int(t), 0)}</b> semaines avant la scène</p>'
                 f'<div class="ligne" aria-hidden="true" style="--t:{max(t, 1):.1f}"><i></i></div><ol>{pas}</ol>')
    else:
        avant = SANS_DATE["precedentes"].get(s["id"])
        frise = ("<p>La fédération n'a pas encore donné le jour. " + (f'L\'édition d\'avant : {avant["date"]}. ' if avant else "")
                 + "La frise se calculera dès qu'il sera connu.</p>")
    lien = (f'<a class="btn clair" href="{esc(s["source_url"])}" rel="nofollow noopener">{"Le site officiel" if confirmed(s) else "La source"}</a>'
            if s.get("source_url") else "")
    etat = "" if confirmed(s) else '<em>à confirmer</em>'
    fin = s.get("date_fin") or s["date_debut"]
    return (f'<details class="show{" tard" if t < 16 else ""}" data-p="{ZONES.get(s["pays"], "eu")}" data-show="{s["date_debut"]}" data-fin="{fin}">'
            f'<summary><time datetime="{s["date_debut"] if precis else s["date_debut"][:7]}"><b>{int(j) if precis else "?"}</b>{MOIS[int(m) - 1]}</time>'
            f'<span><strong>{esc(re.sub(r', .*', '', nom_court(s)) if s['nom'].startswith('NPC') else nom_court(s))}</strong>{esc(lieu)}{etat}</span></summary>'
            f'<div class="outil"><p class="petite">{esc(s["nom"])}. {esc(fed)}. {esc(show_dates(s))}.{(" " + esc(s["niveau"]) + ".") if s.get("niveau") else ""}</p>{frise}{lien}</div></details>')


def mois_html(rows, feds):
    out, courant = [], ""
    for s in rows:
        y, m, _ = s["date_debut"].split("-")
        if (y, m) != courant:
            if courant:
                out.append("</div>")
            courant = (y, m)
            out.append(f'<div class="mois"><h3>{MOIS[int(m) - 1].capitalize()} {y}</h3>')
        out.append(show_html(s, feds))
    return "\n".join(out) + "</div>"


def sans_date_html(data):
    """Les shows qui n'ont pas encore leur date : on donne celle de l'édition d'avant, jamais une date devinée."""
    connus = {s["pays"] for s in data["shows"] if s["federation_id"].startswith("wnbf") and s["federation_id"] != "wnbf-europe"}
    out = []
    for s in SANS_DATE["shows"]:
        if s["pays"] in connus:
            continue
        lieu = ", ".join(x for x in (s.get("ville"), s["pays"]) if x)
        quand = ("les " if " et " in s["date"] else "le " if s["date"][0].isdigit() else "en ") + esc(s["date"])
        lien = f'<a class="btn clair" href="{esc(s["source_url"])}" rel="nofollow noopener">La source</a>' if s.get("source_url") else ""
        out.append(f'<details class="show" data-p="{ZONES.get(s["pays"], "eu")}"><summary><time><b>?</b>2027</time>'
                   f'<span><strong>{esc(s["nom"])}</strong>{esc(lieu)}<br>La dernière fois : {esc(s["date"])}</span></summary>'
                   f'<div class="outil"><p>La date 2027 n\'est pas encore annoncée. La dernière édition était {quand}. '
                   f'Ça te donne la période, pas la date : attends l\'annonce avant de réserver.</p>{lien}</div></details>')
    return f'<div class="mois"><h3>Pas encore de date 2027</h3>{"".join(out)}</div>' if out else ""


def calendar_html(data):
    """Tout le calendrier, mois par mois. Les filtres marchent en CSS, site.js range les mois vides."""
    feds = {f["id"]: f for f in data["federations"]}
    rows = sorted((s for s in data["shows"] if (s.get("date_fin") or s["date_debut"]) >= TODAY), key=lambda s: s["date_debut"])
    tabs = "".join(f'<label><input type="radio" name="pays" value="{v}"{" checked" if v == "pres" else ""}>{t}</label>'
                   for v, t in (("pres", "Belgique, France"), ("eu", "Autour"), ("tous", "Tous")))
    return (f'<section class="pas"><div class="cal" data-cal><fieldset class="choix"><legend class="cache">Choisir un pays</legend>'
            f'<div class="onglets">{tabs}</div></fieldset>'
            f'<label class="bascule"><input type="checkbox" name="tot"><span></span>Seulement ceux où j\'ai encore le temps de sécher</label>\n'
            f'<fieldset class="seche" data-seche hidden><legend>Pour compter avec tes chiffres</legend>'
            f'<label><span>Ton poids</span><span class="euro"><input type="number" inputmode="decimal" min="40" max="200" step="0.1" placeholder="80" data-poids> kg</span></label>'
            f'<label><span>À perdre, à peu près</span><span class="euro"><input type="number" inputmode="decimal" min="0" max="60" step="0.1" placeholder="8" data-perdre> kg</span></label>'
            f'<p role="status" data-besoin></p><p class="petite">Le calcul reste sur ton téléphone. Rien n\'est envoyé.</p></fieldset>\n'
            f'{mois_html(rows, feds)}{sans_date_html(data)}</div></section>')


def federation_shows_html(data, ids):
    """Les shows d'une page fédération, tirés du calendrier (jamais recopiés à la main).
    Au-delà de 10 dates, le reste se déplie : un écran de dates, pas trois."""
    feds = {f["id"]: f for f in data["federations"]}
    rows = sorted((s for s in data["shows"] if s["federation_id"] in ids and (s.get("date_fin") or s["date_debut"]) >= TODAY),
                  key=lambda s: s["date_debut"])
    if not rows:
        return ""
    # Plus de 10 dates : les 6 prochaines et celles de Belgique et de France restent visibles, le reste se déplie.
    vus = rows if len(rows) <= 10 else [s for i, s in enumerate(rows) if i < 6 or ZONES.get(s["pays"], "eu") != "eu"]
    reste = [s for s in rows if s not in vus]
    plus = (f'<details class="plus"><summary>Les {len(reste)} autres dates</summary>'
            f'{"".join(show_html(s, feds) for s in reste)}</details>') if reste else ""
    return f'<section class="pas"><h2>Les dates</h2><div class="cal" data-cal>{"".join(show_html(s, feds) for s in vus)}{plus}</div></section>'


def departs_html(data):
    """Début de sèche à 30, 24 et 16 semaines, pour les shows confirmés au jour près en Belgique et en France."""
    rows = sorted((s for s in data["shows"] if confirmed(s) and s["pays"] in ("Belgique", "France")
                   and s["date_debut"].startswith("2027")
                   and not (s.get("precision_date") or "").lower().startswith(("mois", "approx"))),
                  key=lambda s: s["date_debut"])
    out = ['<div class="tablewrap"><table><thead><tr><th>Show</th><th>Date</th><th>30 semaines avant</th>'
           '<th>24 semaines avant</th><th>16 semaines avant</th></tr></thead><tbody>']
    for s in rows:
        d = dt.date.fromisoformat(s["date_debut"])
        cells = "".join(f"<td>{date_fr((d - dt.timedelta(weeks=n)).isoformat())}</td>" for n in (30, 24, 16))
        out.append(f"<tr><td>{esc(s['nom'])}</td><td>{esc(show_dates(s))}</td>{cells}</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


# Les vidéos de Leni. Vide : la photo reste (accueil) ou le bloc n'existe pas (guide).
# accueil : chemin d'un MP4 dans assets/ (verticale, 30 s). premiere : identifiant de la vidéo YouTube.
VIDEOS = {"accueil": "", "premiere": ""}
APERCU = False  # apercu.py le passe à True pour montrer la place réservée aux vidéos


def video_accueil_html():
    if VIDEOS["accueil"]:
        # la vidéo dit « fais le test juste en dessous » : le bouton la suit toujours
        st = os.path.splitext(VIDEOS["accueil"])[0] + ".vtt"
        piste = f'<track kind="captions" srclang="fr" label="Français" src="/assets/{st}" default>' if os.path.exists(os.path.join("assets", st)) else ""
        return (f'<div class="video-leni"><video controls playsinline preload="none" poster="/assets/photos/trophee-900.webp" '
                f'src="/assets/{VIDEOS["accueil"]}" aria-label="Leni se présente">{piste}</video>'
                f'<a class="btn" href="{APP}/?source=site-accueil-video#scene">Fais le test</a></div>')
    img = ('<img src="/assets/photos/trophee-900.webp" srcset="/assets/photos/trophee-480.webp 480w, /assets/photos/trophee-900.webp 900w" '
           'sizes="(max-width:800px) 100vw, 50vw" alt="Leni avec son trophée et ses médailles" width="900" height="893" loading="lazy">')
    return f'<figure class="place">{img}<figcaption>Aperçu : ta vidéo de présentation ira ici</figcaption></figure>' if APERCU else img


def video_premiere_html():
    v = VIDEOS["premiere"]
    if not v and not APERCU:
        return ""
    img = '<img src="/assets/photos/affiche-video-1000.webp" alt="" width="1000" height="562" loading="lazy">'
    if not v:
        return f'<section class="bande video-guide"><figure class="place">{img}<figcaption>Aperçu : ta vidéo YouTube « Ta première compétition » ira ici</figcaption></figure></section>'
    # un simple lien : aucun cookie YouTube tant qu'on ne clique pas
    return (f'<section class="bande video-guide"><a class="place" href="https://www.youtube.com/watch?v={esc(v)}">{img}'
            f'<span>Voir la vidéo sur YouTube {ic("fleche")}</span></a></section>')


def nom_court(s):
    """Nom d'un show sans sa fin à rallonge, pour tenir sur une ligne de téléphone."""
    if s["id"] == "gnbf-dm-2027":
        return "GNBF, championnat allemand"
    if s["nom"].startswith("NPC Worldwide Natural"):  # même nom partout : la ville et la date les distinguent
        ville = (s.get("ville") or s.get("pays") or "").split(" (")[0].replace("Antwerpen", "Anvers")
        _, mois, jour = s["date_debut"].split("-")
        return f"NPC {'Pro Qualifier' if 'Qualifier' in s['nom'] else 'Natural'}, {ville}, {int(jour)}/{mois}"
    n = s["nom"].split(" (")[0].split(" – ")[0].split(" + ")[0].replace("11th ", "").replace(" German ", " ")
    n = re.sub(r" (Open )?(International )?(Pro/Am |Amateur/Pro |Am/Pro )?Championships?( Amateur/Pro| Am/Pro)?(?= 20|$)", lambda m: "" if "International" in m[0] else " Championships", n)
    return re.sub(r" 20\d\d$", "", n)


def au_jour(s):
    return confirmed(s) and not (s.get("precision_date") or "").lower().startswith(("mois", "approx"))


def outil_date_html(data):
    """Choisir un show et voir quand commencer la sèche. Sans JavaScript : le premier show, calculé ici."""
    rows = sorted((s for s in data["shows"] if au_jour(s)), key=lambda s: s["date_debut"])
    pays = {}
    for s in rows:
        pays.setdefault(s["pays"], []).append(s)
    ordre = sorted(pays, key=lambda p: (["Belgique", "France"].index(p) if p in ("Belgique", "France") else 2, p))
    choisi = next(s for s in rows if s["federation_id"].startswith("wnbf") and s["pays"] == "Belgique")
    opts = "".join(f'<optgroup label="{esc(p)}">' + "".join(
        f'<option value="{s["date_debut"]}"{" selected" if s is choisi else ""}>{esc(nom_court(s))}</option>'
        for s in pays[p]) + "</optgroup>" for p in ordre)
    d = dt.date.fromisoformat(choisi["date_debut"])
    j = {n: date_fr((d - dt.timedelta(weeks=n)).isoformat()) for n in (30, 16)}
    total = max((d - dt.date.today()).days / 7, 1)
    return f"""<form class="outil" data-outil>
<label for="show">Ton show</label>
<select id="show" name="show">{opts}</select>
<p class="compte"><b data-reste>{int(total)}</b> semaines avant la scène</p>
<div class="ligne" aria-hidden="true" style="--t:{total:.1f}"><i></i></div>
<ol>
<li><span>Début de sèche, au plus tôt</span><b data-n="30">{j[30]}</b></li>
<li><span>Au plus tard</span><b data-n="16">{j[16]}</b></li>
<li><span>Le show</span><b data-n="0">{date_fr(choisi["date_debut"])}</b></li>
</ol>
<p data-avis role="status">Repère général : la bonne durée dépend de ton point de départ.</p>
</form>"""


def outil_depart_html(data):
    """Même outil, avec le point de départ : la durée change la date de début."""
    corps = outil_date_html(data)
    choisi = re.search(r'<option value="([^"]+)" selected', corps)[1]
    d = dt.date.fromisoformat(choisi)
    radios = "".join(f'<label><input type="radio" name="depart" value="{n}"{" checked" if n == 24 else ""}><b>{t}</b><span>{n} semaines</span></label>'
                     for n, t in ((16, "Déjà assez sec"), (24, "Je sors d'une prise de masse"), (30, "J'ai beaucoup à perdre")))
    pas = "".join(f'<li><span>{t}</span><b data-n="{n}">{date_fr((d - dt.timedelta(weeks=n)).isoformat())}</b></li>'
                  for n, t in ((24, "Tu commences ta sèche"), (4, "L'idéal : déjà prêt"), (0, "Le show")))
    corps = corps.replace('data-outil>', 'data-outil data-depart>\n<fieldset class="departs"><legend>Ton point de départ</legend>' + radios + "</fieldset>")
    corps = corps.replace('class="ligne"', 'class="ligne une"').replace('style="--t', 'style="--n:24;--t')
    return re.sub(r"<ol>.*?</ol>", lambda _: f"<ol>{pas}</ol>", corps, flags=re.S)


def outil_budget_html():
    """Les frais fixes en barres, puis ce que la personne connaît. Le coach est compté à part, sans aucun prix de notre part."""
    fixes = (("Inscription", 100, 185), ("Tan", 80, 150), ("Licence", 50, 100), ("Antidopage", 45, 100))
    barres = "".join(f'<tr><td>{n}</td><td style="--a:{a};--b:{b}">{a} à {b} €</td></tr>' for n, a, b in fixes)
    champs = "".join(f'<label><span>{t}</span><span class="euro"><input type="number" inputmode="numeric" min="0" max="99999" step="1" placeholder="0" name="{n}"{" data-coach" if n == "coach" else ""}> €</span></label>'
                     for n, t in (("route", "Trajet et hôtel"), ("tenue", "Tenue de scène"), ("plus", "2e catégorie, places, autres"),
                                  ("coach", "Ton coach sur la prépa, si tu en prends un")))
    mini, maxi = sum(f[1] for f in fixes), sum(f[2] for f in fixes)
    return f"""<form class="budget" data-budget data-min="{mini}" data-max="{maxi}">
<p class="somme" role="status"><span data-total>{mini} à {maxi} €</span></p>
<p class="petite" data-note>Pour monter sur scène, en une catégorie.</p>
<p class="petite legende">Trait plein : le prix le plus bas. Trait clair : jusqu'où ça peut monter selon le show.</p>
<table class="barres"><thead class="cache"><tr><th>Poste</th><th>Prix indicatif</th></tr></thead><tbody>{barres}</tbody></table>
<fieldset class="champs"><legend>Ajoute ce que tu connais</legend>{champs}</fieldset>
</form>"""


def related_html(page):
    """Bas des pages filles : les pages sœurs seulement. La page mère et les piliers sont déjà dans le menu, le fil d'Ariane et le pied."""
    links = [p["path"] for p in pages.PAGES if p.get("parent") == page["parent"] and p is not page]
    return ('<nav class="pas suite" aria-label="À lire aussi"><h2>Continue</h2><div>' + "".join(
        f'<a href="{p}">{esc(by_path(p)["nav"])}{ic("fleche")}</a>' for p in links) + "</div></nav>")


def typo(body):
    """Espaces insécables du français, pour qu'un « ? » ou un « € » ne passe jamais seul à la ligne."""
    return re.sub(r" (?=[?!:;»€%›])|(?<=\d) (?=000\b)", "\u00a0", body).replace("« ", "«\u00a0")


def label_cells(body):
    """Chaque case reçoit le titre de sa colonne, affiché sur téléphone où les lignes s'empilent."""
    def table(m):
        heads = re.findall(r"<th>(.*?)</th>", m.group(0))

        def row(r):
            it = iter(heads)
            return re.sub(r"<td>", lambda _: f'<td data-l="{next(it, "")}">', r.group(0))
        return re.sub(r"<tr><td>.*?</tr>", row, m.group(0), flags=re.S)
    return re.sub(r'<div class="tablewrap(?: shows)?"><table>.*?</table>', table, body, flags=re.S)


def events_jsonld(data):
    items = []
    feds = {f["id"]: f for f in data["federations"]}
    for i, s in enumerate(sorted((s for s in data["shows"] if confirmed(s)
                                  and not (s.get("precision_date") or "").lower().startswith(("mois", "approx")))
                                 , key=lambda s: s["date_debut"]), 1):
        f = feds.get(s["federation_id"], {})
        ev = {"@type": "SportsEvent", "name": s["nom"], "startDate": s["date_debut"],
              "endDate": s.get("date_fin") or s["date_debut"], "sport": "Bodybuilding naturel",
              "eventStatus": "https://schema.org/EventScheduled",
              "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
              "location": {"@type": "Place", "name": s.get("ville") or s["pays"],
                           "address": {"@type": "PostalAddress", "addressLocality": s.get("ville") or "",
                                       "addressCountry": s["pays"]}},
              "organizer": {"@type": "Organization", "name": (f.get("nom") or s["federation_id"]).split(" (")[0]}}
        if s.get("source_url"):
            ev["url"] = s["source_url"]
        items.append({"@type": "ListItem", "position": i, "item": ev})
    return [{"@type": "ItemList", "name": "Compétitions de bodybuilding naturel 2027 (France, Belgique et Europe proche)",
             "itemListElement": items}]


def faq_jsonld(faq):
    return [{"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]


def faq_html(faq):
    return "<h2>Questions fréquentes</h2>" + "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def article_jsonld(page):
    return [{"@type": "Article", "headline": page["h1"], "description": page["description"],
             "inLanguage": "fr", "author": {"@id": SITE + "/#leni"}, "publisher": {"@id": SITE + "/#org"},
             "dateModified": page.get("updated", TODAY), "image": SITE + "/assets/partage.jpg", "mainEntityOfPage": SITE + page["path"]}]


def ariane_html(page):
    if not page.get("parent"):
        return ""
    return (f'<nav class="ariane" aria-label="Fil d\'Ariane"><a href="{page["parent"]}">{esc(by_path(page["parent"])["nav"])}</a>'
            f' › <span>{esc(page["nav"])}</span></nav>')


def tete_html(page):
    d = page["design"]
    faits = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in d.get("faits", []))
    txt = ariane_html(page) + f'<h1>{d["grand"]}</h1><p class="accroche">{d["accroche"]}</p>'
    if faits:
        txt += f'<dl class="faits">{faits}</dl>'
    if d.get("bouton2"):  # deux boutons côte à côte : le premier reste le principal
        txt += (f'<div class="actions duo"><a class="btn clair" href="{d["bouton"][0]}">{d["bouton"][1]}</a>'
                f'<a class="btn contour" href="{d["bouton2"][0]}">{d["bouton2"][1]}</a></div>')
    elif d.get("bouton"):
        txt += f'<a class="btn clair" href="{d["bouton"][0]}">{d["bouton"][1]}</a>'
    if not d.get("photo"):
        return f'<header class="tete-page">{txt}</header>'
    nom, w, h, alt, pos = d["photo"]
    petit = next(n for n in (480, 640) if os.path.exists(f"assets/photos/{nom}-{n}.webp"))
    debout = ' class="debout"' if nom == "estrade" else ""
    return (f'<section class="plein"><img src="/assets/photos/{nom}-{w}.webp"{debout} srcset="/assets/photos/{nom}-{petit}.webp {petit}w, /assets/photos/{nom}-{w}.webp {w}w" '
            f'sizes="(max-width:800px) 110vw, 60vw" alt="{esc(alt)}" width="{w}" height="{h}" style="--pos:{pos}" fetchpriority="high"><div>{txt}</div></section>')


def detail_html(page):
    """Le texte complet de la page, une question par bloc replié. Rien n'est caché aux moteurs, tout est dans le HTML."""
    d = page["design"]
    body = re.sub(r"\{(cta_test|filles|calendar|shows)\}", "", page["body"])
    if d.get("ouvert"):
        return f'<section class="pas claire mentions">{body}</section>'
    avant, *blocs = re.split(r"<h2>(.*?)</h2>", body)
    pli = "<details><summary><h3>{}</h3></summary><div>{}</div></details>"
    out = [pli.replace("{}", d.get("avant", "À savoir"), 1).replace("{}", avant, 1)] if avant.strip() else []
    out += [pli.replace("{}", t, 1).replace("{}", c.strip(), 1) for t, c in zip(blocs[::2], blocs[1::2]) if t not in d.get("retire", [])]
    out += [f"<details><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>" for q, a in page.get("faq", [])]
    if page.get("sources"):
        items = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener">{esc(t)}</a></li>' for t, u in page["sources"])
        out.append(f'<details><summary><h3>Mes sources</h3></summary><p>{page.get("lu") or f"Lues le {date_fr(page['lu_le'])}."}</p><ul>{items}</ul></details>')
    return f'<section class="pas claire detail"><h2>Le détail</h2>{"".join(out)}</section>' if out else ""


def dessinee(page):
    d = page["design"]
    out = [tete_html(page), d.get("corps", ""), detail_html(page)]
    if not d.get("sans_final"):
        src = page["path"].strip("/").replace("/", "-")
        out.append(f'<section class="final"><h2>Et toi, t\'en es où ?</h2><p>3 minutes de questions, et tu sais si tu es prêt.</p>'
                   f'<a class="btn clair" href="{{app}}/?source=site-{src}#scene">Fais le test gratuit</a></section>')
    if page.get("parent"):
        out.append(related_html(page))
    return "\n".join(x for x in out if x)


def build():
    data = json.load(open("data/calendrier.json", encoding="utf-8"))
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree("assets", OUT + "/assets")
    ctx = {"releve": date_fr(data["genere_le"]),
           "n_conf": sum(1 for s in data["shows"] if confirmed(s)), "n_tot": len(data["shows"])}
    for p in pages.PAGES:
        body = "<article>" + (dessinee(p) if p.get("design") else p["body"]).format(
                                 **ctx, app=APP, departs=departs_html(data), calendrier=calendar_html(data),
                                 shows=federation_shows_html(data, p.get("feds", [])),
                                 fleche=ic("fleche"), outil_date=outil_date_html(data),
                                 video_accueil=video_accueil_html(), video_premiere=video_premiere_html(),
                                 faq=faq_html(p["faq"]) if p.get("faq") else "",
                                 outil_posing=pages_design.outil_posing(), outil_budget=outil_budget_html(),
                                 outil_depart=outil_depart_html(data))
        jl = [] if p.get("hors_menu") else article_jsonld(p)
        if p.get("faq"):
            jl += faq_jsonld(p["faq"])
        if p.get("calendar"):
            jl += events_jsonld(data)
        if p["path"] == "/a-propos/":
            jl = [{"@type": "ProfilePage", "mainEntity": {"@id": SITE + "/#leni"}}]
        if p["path"] == "/":  # l'accueil présente LF Coaching, ce n'est pas un article
            jl = [{"@type": "WebPage", "@id": SITE + "/#accueil", "url": SITE + "/", "name": p["title"], "description": p["description"],
                   "inLanguage": "fr", "about": {"@id": SITE + "/#org"}, "dateModified": p.get("updated", TODAY)}] + jl[1:]
        if p["path"] == "/accompagnement/":  # ce que LF Coaching vend, dit aux moteurs (sans prix : il se donne en appel)
            jl.append({"@type": "Service", "name": "Accompagnement LF Coaching", "serviceType": "Coaching en ligne en bodybuilding naturel",
                       "description": p["description"], "url": SITE + p["path"], "provider": {"@id": SITE + "/#org"},
                       "areaServed": ["BE", "FR"], "availableLanguage": "fr"})
        body = label_cells(body) + "</article>"
        d = OUT + p["path"]
        os.makedirs(d, exist_ok=True)
        with open(d + "index.html", "w", encoding="utf-8") as fh:
            fh.write(layout(p, typo(body), jl))
    # 404
    with open(OUT + "/404.html", "w", encoding="utf-8") as fh:
        fh.write(layout({"path": "/404/", "nav": "Page introuvable", "title": "Page introuvable · LF Coaching",
                         "description": "Cette page n'existe pas.", "noindex": True},
                        '<article><h1>Page introuvable</h1><p><a href="/">Retour à l\'accueil</a></p></article>', []))
    # sitemap, robots, llms.txt, CNAME
    urls = "".join(f"<url><loc>{SITE}{p['path']}</loc><lastmod>{p.get('updated', TODAY)}</lastmod></url>"
                   for p in pages.PAGES)
    open(OUT + "/sitemap.xml", "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    bots = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
            "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Applebot-Extended"]
    open(OUT + "/robots.txt", "w").write(
        "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    llms = ["# LF Coaching (thelfmethod.com)", "",
            "> Coaching en ligne en bodybuilding naturel par Leni Fauconnier (Belgique). Calendrier des compétitions "
            "naturelles en France et en Belgique, guide de la première compétition, comparatif des fédérations naturelles "
            "(WNBF, NPC Natural, AFBBN, NCOBB, INBA). Contenu en français, sources officielles citées, dates marquées "
            "« confirmé » seulement quand elles viennent de la fédération.", "", "## Pages"]
    llms += [f"- [{p['h1']}]({SITE}{p['path']}): {p['description']}" for p in pages.PAGES if not p.get("hors_menu")]
    llms += ["", "## Optional", f"- [App LF Coaching]({APP}/): test « Ta première compète », guides gratuits, appel découverte"]
    open(OUT + "/llms.txt", "w", encoding="utf-8").write("\n".join(llms) + "\n")
    open(OUT + "/CNAME", "w").write("thelfmethod.com\n")
    open(OUT + "/.nojekyll", "w").write("")
    open(f"{OUT}/{INDEXNOW}.txt", "w").write(INDEXNOW)
    print(f"OK : {len(pages.PAGES)} pages, {ctx['n_conf']}/{ctx['n_tot']} shows confirmés, relevé du {ctx['releve']}")


if __name__ == "__main__":
    build()
