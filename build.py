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
import shutil

import pages

SITE = "https://thelfmethod.com"
APP = "https://app.thelfmethod.com"
OUT = "_site"
TODAY = dt.date.today().isoformat()

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]

PERSON = {
    "@type": "Person", "@id": SITE + "/#leni", "name": "Leni Fauconnier",
    "jobTitle": "Coach en bodybuilding naturel", "url": SITE + "/a-propos/",
    "image": SITE + "/assets/leni-profil.jpg",
    "sameAs": ["https://www.instagram.com/leni_fit_/"],
    "hasCredential": ["EREPS niveau 4", "NASM"],
    "worksFor": {"@id": SITE + "/#org"},
}
ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": "LF Coaching",
    "url": SITE + "/", "logo": SITE + "/assets/icon-192.png",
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


def confirmed(s):
    return s["statut_information"] == "verifie_source_officielle"


def layout(page, body, jsonld):
    path = page["path"]
    url = SITE + path
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}]
    if path != "/":
        crumbs.append({"@type": "ListItem", "position": 2, "name": page["nav"], "item": url})
    graph = [ORG, PERSON,
             {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "LF Coaching",
              "inLanguage": "fr", "publisher": {"@id": SITE + "/#org"}},
             {"@type": "BreadcrumbList", "itemListElement": crumbs}] + jsonld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(
        f'<a href="{p["path"]}"{" aria-current=page" if p["path"] == path else ""}>{esc(p["nav"])}</a>'
        for p in pages.PAGES if p["path"] != "/")
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["description"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_BE">
<meta property="og:site_name" content="LF Coaching">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/leni-hero.jpg">
<meta name="theme-color" content="#192E33">
<link rel="icon" href="/assets/icon-192.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/outfit-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top"><a class="brand" href="/"><img src="/assets/logo-creme.png" alt="" width="32" height="32"> LF Coaching</a>
<nav>{nav}</nav></header>
<main>
{body}
</main>
<footer>
<p><a href="/">LF Coaching</a> · Leni Fauconnier · coaching en ligne en bodybuilding naturel (Belgique, France) · <a href="https://www.instagram.com/leni_fit_/">Instagram @leni_fit_</a> · <a href="{APP}/?source=site-pied">L'app LF</a></p>
<p class="small">Page mise à jour le {date_fr(page.get("updated", TODAY))}. Les informations sur les fédérations et les dates peuvent changer : vérifie toujours sur le site de la fédération avant de t'inscrire.</p>
</footer>
</body>
</html>
"""


def cta(page, label, anchor="#point"):
    src = page["path"].strip("/").replace("/", "-") or "accueil"
    return (f'<p class="cta"><a class="btn" href="{APP}/?source=site-{src}{anchor}">{esc(label)}</a></p>')


def calendar_html(data):
    shows = sorted(data["shows"], key=lambda s: s["date_debut"])
    feds = {f["id"]: f for f in data["federations"]}
    groups = [("Belgique", ["Belgique"]), ("France", ["France"]),
              ("Pas loin : Monaco, Pays-Bas, Allemagne, Royaume-Uni, Espagne, Italie",
               ["Monaco", "Pays-Bas", "Allemagne", "Royaume-Uni", "Espagne", "Italie"])]
    out = []
    for title, countries in groups:
        rows = [s for s in shows if s["pays"] in countries]
        if not rows:
            continue
        out.append(f"<h2>{esc(title)}</h2>")
        out.append('<div class="tablewrap"><table><thead><tr><th>Date</th><th>Compétition</th><th>Lieu</th>'
                   '<th>Fédération</th><th>Statut</th></tr></thead><tbody>')
        for s in rows:
            f = feds.get(s["federation_id"], {})
            fname = (f.get("nom") or s["federation_id"]).split(" (")[0].split(" – ")[0]
            lieu = ", ".join(x for x in [s.get("ville"), s["pays"]] if x)
            st = ('<span class="ok">confirmé</span>' if confirmed(s)
                  else '<span class="wait">à confirmer</span>')
            name = esc(s["nom"])
            if s.get("source_url"):
                name = f'<a href="{esc(s["source_url"])}" rel="nofollow noopener">{name}</a>'
            out.append(f"<tr><td>{esc(show_dates(s))}</td><td>{name}<br><small>{esc(s.get('niveau') or '')}</small></td>"
                       f"<td>{esc(lieu)}</td><td>{esc(fname)}</td><td>{st}</td></tr>")
        out.append("</tbody></table></div>")
    return "\n".join(out)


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
             "dateModified": page.get("updated", TODAY), "mainEntityOfPage": SITE + page["path"]}]


def build():
    data = json.load(open("data/calendrier.json", encoding="utf-8"))
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree("assets", OUT + "/assets")
    ctx = {"calendar": calendar_html(data), "releve": date_fr(data["genere_le"]),
           "n_conf": sum(1 for s in data["shows"] if confirmed(s)), "n_tot": len(data["shows"])}
    for p in pages.PAGES:
        body = f'<article><h1>{esc(p["h1"])}</h1>\n<p class="lead">{p["lead"]}</p>\n'
        body += p["body"].format(**ctx, cta_point=cta(p, p.get("cta", "Fais le point sur ta première compète")),
                                 cta_guide=cta(p, "Ouvrir le guide gratuit dans l'app", "#scene"), app=APP)
        jl = article_jsonld(p)
        if p.get("faq"):
            body += faq_html(p["faq"])
            jl += faq_jsonld(p["faq"])
        if p.get("calendar"):
            jl += events_jsonld(data)
        if p["path"] == "/a-propos/":
            jl = [{"@type": "ProfilePage", "mainEntity": {"@id": SITE + "/#leni"}}]
        body += "</article>"
        d = OUT + p["path"]
        os.makedirs(d, exist_ok=True)
        with open(d + "index.html", "w", encoding="utf-8") as fh:
            fh.write(layout(p, body, jl))
    # 404
    with open(OUT + "/404.html", "w", encoding="utf-8") as fh:
        fh.write(layout({"path": "/404/", "nav": "Page introuvable", "title": "Page introuvable · LF Coaching",
                         "description": "Cette page n'existe pas."},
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
    llms += [f"- [{p['h1']}]({SITE}{p['path']}): {p['description']}" for p in pages.PAGES]
    llms += ["", "## Optional", f"- [App LF Coaching]({APP}/): test « Ta première compète », guides gratuits, appel découverte"]
    open(OUT + "/llms.txt", "w", encoding="utf-8").write("\n".join(llms) + "\n")
    open(OUT + "/CNAME", "w").write("thelfmethod.com\n")
    open(OUT + "/.nojekyll", "w").write("")
    print(f"OK : {len(pages.PAGES)} pages, {ctx['n_conf']}/{ctx['n_tot']} shows confirmés, relevé du {ctx['releve']}")


if __name__ == "__main__":
    build()
