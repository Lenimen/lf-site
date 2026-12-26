#!/usr/bin/env python3
"""Contrôle thelfmethod.com avant et après la mise en ligne. Aucune dépendance, ne modifie rien.

python3 controle.py avant      : avant la bascule, ou avant une fusion dans main une fois le site en ligne :
                                 le site est prêt, les mails et l'app répondent, le domaine est là où on l'attend
python3 controle.py apres      : le domaine mène au site, HTTPS marche, les mails et l'app sont intacts
python3 controle.py mails      : seulement les mails et l'app (à relancer après un retour en arrière)
python3 controle.py indexnow   : prévient Bing des pages du site (à lancer une fois « apres » au vert)
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request

import build
import pages

DOMAINE = "thelfmethod.com"
GITHUB = {"185.199.108.153", "185.199.109.153", "185.199.110.153", "185.199.111.153"}
OVH = {"213.186.33.5"}
# Relevé du 22/12/2026 : ces lignes ne doivent JAMAIS changer pendant la bascule.
INTACT = [
    ("", "MX", {"1 mx1.mail.ovh.net", "5 mx2.mail.ovh.net", "100 mx3.mail.ovh.net"}),
    ("", "TXT", {"v=spf1 include:mx.ovh.com -all"}),
    ("contact", "MX", {"1 mx4.mail.ovh.net", "10 mx3.mail.ovh.net"}),
    ("send", "CNAME", {"send.forge.rmta.net"}),
    ("app", "CNAME", {"lenimen.github.io"}),
]
# Adresses déjà partagées (messages, stories, bio) : elles ne sont pas sur le domaine nu et doivent continuer de répondre.
PARTAGEES = [
    "https://app.thelfmethod.com/",
    "https://app.thelfmethod.com/confidentialite.html",
    "https://lfauconnier27.systeme.io/5e2d6ea8",
    "https://lfauconnier27.systeme.io/98dd870d",
    "https://lfauconnier27.systeme.io/0fa00707",
    "https://cal.com/leni-fauconnier/decouverte",
]
TYPES = {"A": 1, "CNAME": 5, "MX": 15, "TXT": 16}
echecs = 0


def note(ok, texte):
    global echecs
    echecs += not ok
    print(("OK     " if ok else "ÉCHEC  ") + texte)


def dns(nom, typ):
    hote = f"{nom}.{DOMAINE}" if nom else DOMAINE
    with urllib.request.urlopen(f"https://dns.google/resolve?name={hote}&type={typ}", timeout=20) as r:
        rep = json.load(r).get("Answer", [])
    return {a["data"].rstrip(".").strip('"') for a in rep
            if a["type"] == TYPES[typ] and a["name"].rstrip(".").lower() == hote}


def ouvre(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (controle site)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, url, e.read().decode("utf-8", "replace")
    except OSError as e:
        return 0, url, str(e)


def mails():
    for nom, typ, attendu in INTACT:
        vu = dns(nom, typ)
        note(attendu <= vu if typ == "TXT" else vu == attendu, f"DNS {nom or '(domaine)'} {typ} intact : {sorted(vu)}")
    note(any(t.startswith("v=DMARC1; p=none") for t in dns("_dmarc", "TXT")), "DNS _dmarc TXT intact")
    note(any(t.startswith("p=") for t in dns("resend._domainkey", "TXT")), "DNS signature des e-mails de l'app (resend) présente")
    for url in PARTAGEES:
        code, _, _ = ouvre(url)
        note(code == 200, f"adresse déjà partagée {url} : {code}")


def avant():
    build.build()
    manquants = []
    for p in pages.PAGES:
        html = open(build.OUT + p["path"] + "index.html", encoding="utf-8").read()
        for lien in re.findall(r'(?:href|src)="(/[^"#]*)', html):
            if not os.path.exists(build.OUT + lien + ("index.html" if lien.endswith("/") else "")):
                manquants.append(p["path"] + " -> " + lien)
    note(not manquants, f"liens internes des {len(pages.PAGES)} pages : {manquants or 'tous bons'}")
    ici = dns("", "A")
    if ici == GITHUB:
        # Site en ligne depuis le 26/12/2026 : « avant » se lance alors avant une fusion dans main, qui publie.
        note(True, f"site déjà en ligne, domaine vers GitHub : {sorted(ici)}")
    else:
        note(ici == OVH, f"domaine pas encore basculé : {sorted(ici)}")
        a_retirer = {t for n in ("", "www") for t in dns(n, "TXT") if re.match(r"\d\|", t)}
        print(f"INFO   lignes TXT de la redirection OVH à retirer pendant la bascule : {sorted(a_retirer) or 'aucune'}")
    mails()


def apres():
    note(dns("", "A") == GITHUB, f"domaine vers GitHub : {sorted(dns('', 'A'))}")
    note(dns("www", "CNAME") == {"lenimen.github.io"}, f"www vers GitHub : {sorted(dns('www', 'CNAME'))}")
    for p in pages.PAGES:
        code, fin, html = ouvre(build.SITE + p["path"])
        note(code == 200 and build.esc(p["title"]) in html, f"{fin} : {code}")
    for depart in (f"http://{DOMAINE}/", f"https://www.{DOMAINE}/"):
        code, fin, _ = ouvre(depart)
        note(code == 200 and fin == build.SITE + "/", f"{depart} arrive sur {fin}")
    note(ouvre(build.SITE + "/page-qui-n-existe-pas/")[0] == 404, "une adresse inconnue répond 404")
    for f in ("sitemap.xml", "robots.txt", "llms.txt", build.INDEXNOW + ".txt", "assets/partage.jpg"):
        note(ouvre(f"{build.SITE}/{f}")[0] == 200, f"/{f}")
    mails()


def indexnow():
    corps = {"host": DOMAINE, "key": build.INDEXNOW, "keyLocation": f"{build.SITE}/{build.INDEXNOW}.txt",
             "urlList": [build.SITE + p["path"] for p in pages.PAGES]}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps(corps).encode(),
                                 {"Content-Type": "application/json; charset=utf-8"})
    try:
        code = urllib.request.urlopen(req, timeout=25).status
    except urllib.error.HTTPError as e:
        code = e.code
    note(code in (200, 202), f"IndexNow : {code}")


if __name__ == "__main__":
    choix = {"avant": avant, "apres": apres, "mails": mails, "indexnow": indexnow}
    if len(sys.argv) != 2 or sys.argv[1] not in choix:
        sys.exit(__doc__)
    choix[sys.argv[1]]()
    print(f"\n{'TOUT EST BON' if not echecs else str(echecs) + ' POINT(S) À RÉGLER'}")
    sys.exit(bool(echecs))
