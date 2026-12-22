#!/usr/bin/env python3
"""Range tout le site dans une seule page de relecture (menu en haut, rien à mettre en ligne).

Lancer après build.py : python3 apercu.py sortie.html
"""
import base64
import json
import re
import sys

import build
import pages

B64 = {".jpg": "image/jpeg", ".png": "image/png", ".woff2": "font/woff2"}


def data(chemin):
    ext = chemin[chemin.rindex("."):]
    return f"data:{B64[ext]};base64," + base64.b64encode(open(build.OUT + chemin, "rb").read()).decode()


def cle(chemin):
    return "p" + chemin.rstrip("/").replace("/", "-")


def section(p):
    html = open(build.OUT + p["path"] + "index.html", encoding="utf-8").read()
    corps = re.search(r"<body>(.*)</body>", html, re.S)[1]
    k = cle(p["path"])
    corps = re.sub(r' id="([^"]+)"', lambda m: f' id="{k}--{m[1]}"', corps)
    corps = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{k}--{m[1]}"', corps)
    corps = re.sub(r'href="(/[^"#]*)"', lambda m: f'href="#{cle(m[1])}"', corps)
    corps = re.sub(r'<a ((?:class="btn" )?)href="http', r'<a \1target="_blank" href="http', corps)
    corps = corps.replace('<img src="/', '<img data-i="/')
    return f'<div class="pg" data-p="{k}" hidden>{corps}</div>'


def main(sortie):
    css = open("assets/style.css", encoding="utf-8").read()
    css = re.sub(r"url\((/assets/[^)]+)\)", lambda m: f"url({data(m[1])})", css)
    css += (".barre{position:sticky;top:0;z-index:9;background:#EBE3D0;border-bottom:1px solid #C9BFA6;padding:10px 16px;"
            "display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;font-size:15px}"
            ".barre select{font:inherit;padding:8px;max-width:100%;color:#192E33;background:#F5EFE0;border:1px solid #C9BFA6;border-radius:6px}"
            "[id]{scroll-margin-top:90px}")
    corps = "\n".join(section(p) for p in pages.PAGES)
    images = {i: data(i) for i in sorted(set(re.findall(r'data-i="([^"]+)"', corps)))}
    choix = "".join(f'<option value="{cle(p["path"])}">{build.esc(p["nav"])}</option>' for p in pages.PAGES)
    titre = f"Aperçu du site thelfmethod.com, {len(pages.PAGES)} pages"
    js = """document.querySelectorAll('img[data-i]').forEach(i=>i.src=I[i.dataset.i]);
const S=document.getElementById('choix');function go(){let h=decodeURIComponent(location.hash.slice(1))||'p';let [p,a]=h.split('--');if(!document.querySelector('.pg[data-p="'+p+'"]'))p='p';document.querySelectorAll('.pg').forEach(e=>e.hidden=e.dataset.p!==p);S.value=p;const t=a&&document.getElementById(h);t?t.scrollIntoView():scrollTo(0,0)}
S.onchange=()=>location.hash=S.value;addEventListener('hashchange',go);go();"""
    with open(sortie, "w", encoding="utf-8") as fh:
        fh.write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                 f'''<meta name="robots" content="noindex"><title>{titre}</title><meta name="claude:search" content="Aperçu de relecture d'un site sur le bodybuilding naturel (calendrier 2027, fédérations, première compétition). Un menu en haut choisit la page à lire. Fond crème, texte pétrole."><style>{css}</style></head><body>'''
                 f'<div class="barre"><label for="choix">Aperçu, rien n\'est en ligne. Page à relire :</label><select id="choix">{choix}</select></div>'
                 f'{corps}<script>const I={json.dumps(images)};{js}</script></body></html>')
    print(f"OK : {sortie}, {len(pages.PAGES)} pages")


if __name__ == "__main__":
    main(sys.argv[1])
