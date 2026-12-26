#!/usr/bin/env python3
"""Range tout le site dans une seule page de relecture (menu en haut, rien à mettre en ligne).

Tout le site : python3 apercu.py sortie.html
Quelques pages seulement : python3 apercu.py sortie.html / /premiere-competition/
"""
import base64
import json
import re
import sys

import build
import pages

B64 = {".jpg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2"}


def data(chemin):
    ext = chemin[chemin.rindex("."):]
    return f"data:{B64[ext]};base64," + base64.b64encode(open(build.OUT + chemin, "rb").read()).decode()


def cle(chemin):
    return "p" + chemin.rstrip("/").replace("/", "-")


def section(p):
    html = open(build.OUT + p["path"] + "index.html", encoding="utf-8").read()
    corps = re.search(r"<body>(.*)</body>", html, re.S)[1].replace('<script src="/assets/site.js" defer></script>', "")
    corps = re.sub(r' srcset="[^"]*"| sizes="[^"]*"', "", corps)
    k = cle(p["path"])
    corps = re.sub(r' id="([^"]+)"', lambda m: f' id="{k}--{m[1]}"', corps)
    corps = re.sub(r' for="([^"]+)"', lambda m: f' for="{k}--{m[1]}"', corps)
    corps = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{k}--{m[1]}"', corps)
    corps = re.sub(r'href="(/[^"#]*)"', lambda m: f'href="#{cle(m[1])}"', corps)
    corps = re.sub(r'<a ((?:class="[^"]*" )?)href="http', r'<a \1target="_blank" href="http', corps)
    # toutes les pages partagent un seul document : sans ce préfixe, leurs onglets se décocheraient entre pages
    corps = re.sub(r'(<input type="radio" name=")', rf'\1{k}--', corps)
    corps = corps.replace('<img src="/', '<img data-i="/')
    return f'<div class="pg" data-p="{k}" hidden>{corps}</div>'


def main(sortie, chemins):
    build.APERCU = True
    build.build()
    choisies = [p for p in pages.PAGES if not chemins or p["path"] in chemins]
    css = open("assets/style.css", encoding="utf-8").read()
    css = re.sub(r"url\((/assets/[^)]+)\)", lambda m: f"url({data(m[1])})", css)
    css = css.replace("100svh", "calc(100svh - 54px)")  # la barre de l'aperçu prend de la hauteur
    css += (".barre{position:sticky;top:0;z-index:9;background:#EBE3D0;border-bottom:1px solid #C9BFA6;padding:10px 16px;"
            "display:flex;gap:6px 12px;align-items:center;font-size:15px}.barre{position:static;font-size:14px;padding:8px 20px}"
            "#absent{position:fixed;z-index:20;left:16px;right:16px;bottom:104px;margin:auto;max-width:420px;background:#F4EEE1;color:#192E33;"
            "padding:14px 18px;border-radius:18px;box-shadow:0 10px 30px #0b171a66;text-align:center}"
            ".barre select{font:inherit;padding:8px;max-width:100%;color:#192E33;background:#F5EFE0;border:1px solid #C9BFA6;border-radius:6px}"
            )
    corps = "\n".join(section(p) for p in choisies)
    images = {i: data(i) for i in sorted(set(re.findall(r'data-i="([^"]+)"', corps)))}
    choix = "".join(f'<option value="{cle(p["path"])}">{build.esc(p["nav"])}</option>' for p in choisies)
    titre = "Le nouveau site thelfmethod.com, en aperçu"
    texte = "Aperçu, page :"
    site_js = open("assets/site.js", encoding="utf-8").read()
    js = """document.querySelectorAll('img[data-i]').forEach(i=>i.src=I[i.dataset.i]);
const S=document.getElementById('choix');function go(){let h=decodeURIComponent(location.hash.slice(1))||'p';let [p,a]=h.split('--');if(!document.querySelector('.pg[data-p="'+p+'"]')){const m=document.getElementById('absent');m.hidden=false;clearTimeout(m.t);m.t=setTimeout(()=>m.hidden=true,3500);history.replaceState(null,'','#'+(S.value||'p'));return}document.querySelectorAll('.pg').forEach(e=>e.hidden=e.dataset.p!==p);S.value=p;const t=a&&document.getElementById(h);t?t.scrollIntoView():scrollTo({top:0,behavior:'instant'})}
S.onchange=()=>location.hash=S.value;addEventListener('hashchange',go);go();"""
    with open(sortie, "w", encoding="utf-8") as fh:
        fh.write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                 f'''<meta name="robots" content="noindex"><title>{titre}</title><meta name="claude:search" content="Aperçu de relecture du site de bodybuilding naturel thelfmethod.com, 19 pages : calendrier 2027 avec frise de prépa, première compétition, catégories, posing guidé, budget, fédérations, coaching. Rien n'est en ligne."><style>{css}</style></head><body>'''
                 f'<div class="barre"><label for="choix">{texte}</label><select id="choix">{choix}</select></div>'
                 f'{corps}<div id="absent" role="status" hidden>Cette page n\'est pas dans l\'aperçu.</div><script>const I={json.dumps(images)};{js}\n{site_js}</script></body></html>')
    print(f"OK : {sortie}, {len(choisies)} pages")
    build.APERCU = False
    build.build()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
