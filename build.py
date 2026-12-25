#!/usr/bin/env python3
"""Génère le site statique thelfmethod.com dans _site/.

Une seule source pour les dates : data/calendrier.json (copie filtrée du fichier
calendrier-competitions-naturelles.json du projet LF). Les textes sont dans pages.py.
Lancer : python3 build.py   (aucune dépendance)
"""
import datetime as dt
import html
import json
import os
import re
import shutil

import pages

SITE = "https://thelfmethod.com"
APP = "https://app.thelfmethod.com"
OUT = "_site"
INDEXNOW = "0e0616f093dcbc138729956df0c03b57"  # clé publique : prouve à Bing que le site est à nous (voir controle.py)
TODAY = dt.date.today().isoformat()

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

PERSON = {
    "@type": "Person", "@id": SITE + "/#leni", "name": "Leni Fauconnier",
    "jobTitle": "Coach en bodybuilding naturel", "url": SITE + "/a-propos/",
    "image": SITE + "/assets/leni-profil.jpg",
    "sameAs": ["https://www.instagram.com/leni_fit_/"],
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n} for n in ("EREPS niveau 4", "NASM")],
    "worksFor": {"@id": SITE + "/#org"},
}
ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": "LF Coaching",
    "url": SITE + "/", "logo": SITE + "/assets/icon-192.png", "email": "leni@thelfmethod.com",
    "sameAs": ["https://www.instagram.com/leni_fit_/"],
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
    if page.get("parent"):
        links = " › ".join(f'<a href="{p}">{esc(n)}</a>' for n, p in trail[:-1])
        body = f'<nav class="ariane" aria-label="Fil d\'Ariane">{links} › <span>{esc(page["nav"])}</span></nav>\n{body}'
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
<link rel="icon" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="top"><a class="brand" href="/"><img src="/assets/logo-creme.png" alt="" width="32" height="32">LF Coaching</a>
<nav aria-label="Menu">{nav}</nav>
<a class="btn clair petit-btn" href="{APP}/?source=site-{src}#scene">Fais le test</a></header>
<main id="contenu"{'' if page.get("pleine") else ' class="texte"'}>
{body}
</main>
<footer><div>
<nav aria-label="Toutes les pages">{pied}<a href="https://www.instagram.com/leni_fit_/">Instagram @leni_fit_</a><a href="{APP}/?source=site-pied">L'app LF</a></nav>
<p>LF Coaching · Leni Fauconnier · coaching en ligne en bodybuilding naturel (Belgique, France)</p>
<p class="small">Page mise à jour le {date_fr(page.get("updated", TODAY))}. Les informations sur les fédérations et les dates peuvent changer : vérifie toujours sur le site de la fédération avant de t'inscrire.</p>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def cta(page, label, anchor="#scene"):
    src = page["path"].strip("/").replace("/", "-") or "accueil"
    return (f'<p class="cta"><a class="btn" href="{APP}/?source=site-{src}{anchor}">{esc(label)}</a></p>')


def calendar_html(data):
    shows = sorted(data["shows"], key=lambda s: s["date_debut"])
    feds = {f["id"]: f for f in data["federations"]}
    groups = [("Belgique", ["Belgique"]), ("France", ["France"]),
              ("Pas loin : Luxembourg, Monaco, Pays-Bas, Allemagne, Royaume-Uni, Irlande, Espagne, Italie",
               ["Luxembourg", "Monaco", "Pays-Bas", "Allemagne", "Royaume-Uni", "Irlande", "Espagne", "Italie"])]
    out = []
    for title, countries in groups:
        rows = [s for s in shows if s["pays"] in countries]
        if not rows:
            continue
        out.append(f"<h2>{esc(title)}</h2>")
        out.append(shows_table(rows, feds))
    return "\n".join(out)


def shows_table(rows, feds):
    out = ['<div class="tablewrap shows"><table><thead><tr><th>Date</th><th>Compétition</th><th>Lieu</th>'
           '<th>Fédération</th><th>Statut</th></tr></thead><tbody>']
    for s in rows:
        f = feds.get(s["federation_id"], {})
        fname = (f.get("nom") or s["federation_id"]).split(" (")[0].split(" – ")[0]
        lieu = ", ".join(dict.fromkeys(x for x in [s.get("ville"), s["pays"]] if x))
        st = ('<span class="ok">confirmé</span>' if confirmed(s)
              else '<span class="wait">à confirmer</span>')
        name = esc(s["nom"])
        if s.get("source_url"):
            name = f'<a href="{esc(s["source_url"])}" rel="nofollow noopener">{name}</a>'
        out.append(f"<tr><td>{esc(show_dates(s))}</td><td>{name}<br><small>{esc(s.get('niveau') or '')}</small></td>"
                   f"<td>{esc(lieu)}</td><td>{esc(fname)}</td><td>{st}</td></tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def federation_shows_html(data, ids):
    """Tableau des shows d'une page fédération, tiré du calendrier (jamais recopié à la main)."""
    feds = {f["id"]: f for f in data["federations"]}
    rows = sorted((s for s in data["shows"] if s["federation_id"] in ids), key=lambda s: s["date_debut"])
    return shows_table(rows, feds) if rows else ""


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


def prochains_html(data):
    rows = sorted((s for s in data["shows"] if au_jour(s) and s["pays"] in ("Belgique", "France") and s["date_debut"][:4] == "2027"),
                  key=lambda s: s["date_debut"])
    out = []
    for s in rows:
        _, m, j = s["date_debut"].split("-")
        ville = (s.get("ville") or "").split(" (")[0]
        out.append(f'<li data-fin="{s.get("date_fin") or s["date_debut"]}"><a href="{esc(s["source_url"])}" rel="nofollow noopener">'
                   f'<time datetime="{s["date_debut"]}"><b>{int(j)}</b>{MOIS[int(m) - 1]}</time>'
                   f'<span><strong>{esc(s["nom"].split(" (")[0])}</strong>{esc(", ".join(x for x in (ville, s["pays"]) if x))}</span>{ic("fleche")}</a></li>')
    return '<ul class="shows-liste">' + "".join(out) + "</ul>"


def children_html(path):
    cards = "".join(f'<a class="card" href="{p["path"]}"><strong>{esc(p["nav"])}</strong><span>{esc(p["carte"])}</span></a>'
                    for p in pages.PAGES if p.get("parent") == path)
    return f'<div class="cards">{cards}</div>' if cards else ""


PILIERS = ["/competitions-naturelles/", "/premiere-competition/", "/federations/"]


def related_html(page):
    """Bas des pages filles : les pages sœurs, puis les pages piliers."""
    sisters = [p for p in pages.PAGES if p.get("parent") == page["parent"] and p is not page]
    links = [page["parent"]] + [p["path"] for p in sisters] + [p for p in PILIERS if p != page["parent"]]
    return ('<h2>À lire aussi</h2><ul class="liens">' + "".join(
        f'<li><a href="{p}">{esc(by_path(p)["nav"])}</a></li>' for p in links) + "</ul>")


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


def sources_html(page):
    items = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener">{esc(t)}</a></li>' for t, u in page["sources"])
    return f'<h2>Sources</h2><p>Lues le {date_fr(page["lu_le"])}.</p><ul>{items}</ul>'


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


def build():
    data = json.load(open("data/calendrier.json", encoding="utf-8"))
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree("assets", OUT + "/assets")
    ctx = {"calendar": calendar_html(data), "releve": date_fr(data["genere_le"]),
           "n_conf": sum(1 for s in data["shows"] if confirmed(s)), "n_tot": len(data["shows"])}
    for p in pages.PAGES:
        body = "<article>" if p.get("pleine") else f'<article><h1>{esc(p["h1"])}</h1>\n<p class="lead">{p["lead"]}</p>\n'
        body += p["body"].format(**ctx, cta_test=cta(p, p.get("cta", "Fais le test gratuit")), app=APP,
                                 filles=children_html(p["path"]), departs=departs_html(data),
                                 shows=federation_shows_html(data, p.get("feds", [])),
                                 fleche=ic("fleche"), outil_date=outil_date_html(data), prochains=prochains_html(data),
                                 video_accueil=video_accueil_html(), video_premiere=video_premiere_html(),
                                 faq=faq_html(p["faq"]) if p.get("faq") else "")
        jl = [] if p.get("hors_menu") else article_jsonld(p)
        if p.get("faq"):
            if not p.get("pleine"):
                body += faq_html(p["faq"])
            jl += faq_jsonld(p["faq"])
        if p.get("calendar"):
            jl += events_jsonld(data)
        if p["path"] == "/a-propos/":
            jl = [{"@type": "ProfilePage", "mainEntity": {"@id": SITE + "/#leni"}}]
        if p.get("sources"):
            body += sources_html(p)
        if p.get("parent"):
            body += related_html(p)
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
            "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Applebot-Extended"]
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
