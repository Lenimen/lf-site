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
            "display:flex;gap:6px 12px;align-items:center;font-size:15px}.barre{position:static;font-size:14px;padding:8px 14px}"
            "#absent{position:fixed;z-index:20;left:16px;right:16px;bottom:104px;margin:auto;max-width:420px;background:#F4EEE1;color:#192E33;"
            "padding:14px 18px;border-radius:18px;box-shadow:0 10px 30px #0b171a66;text-align:center}"
            ".barre select{font:inherit;padding:8px;max-width:100%;color:#192E33;background:#F5EFE0;border:1px solid #C9BFA6;border-radius:6px}"
            ".barre select{min-width:0;flex:0 1 230px;text-overflow:ellipsis}#vue{display:flex;gap:2px;margin:0 0 0 auto;padding:3px;border:0;border-radius:99px;background:#192E3318}"
            "#vue{flex:none}#vue label{position:relative;padding:6px 10px;white-space:nowrap;border-radius:99px;font-weight:600}#vue input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}"
            "#vue label:has(:checked){background:#192E33;color:#EBE3D0}#vue label:has(:focus-visible){outline:3px solid #C98A2B}"
            ".dedans .barre,.encadre .pg{display:none}.encadre{overflow:hidden;background:#C9BFA6}iframe{display:block;border:0;transform-origin:0 0;background:#EBE3D0}"
            )
    corps = "\n".join(section(p) for p in choisies)
    images = {i: data(i) for i in sorted(set(re.findall(r'data-i="([^"]+)"', corps)))}
    choix = "".join(f'<option value="{cle(p["path"])}">{build.esc(p["nav"])}</option>' for p in choisies)
    titre = "Le nouveau site thelfmethod.com, en aperçu"
    resume = (f"Aperçu de relecture du site de bodybuilding naturel thelfmethod.com, {len(choisies)} pages : calendrier 2027 avec frise de prépa, "
              "première compétition, catégories, posing guidé, budget, fédérations, coaching. Version de travail : elle peut être en avance sur le site en ligne.")
    # Une seule page demandée (« donne-moi la page Qui je suis ») : l'aperçu s'ouvre dessus et porte son nom.
    depart = "p" if any(p["path"] == "/" for p in choisies) else cle(choisies[0]["path"])
    if len(choisies) == 1:
        titre = f'{choisies[0]["nav"]} : la page seule, en aperçu'
        resume = f'Aperçu de relecture d\'une page du site thelfmethod.com : {choisies[0]["nav"]}. Version de travail : elle peut être en avance sur le site en ligne.'
    texte = "Page à relire"
    site_js = open("assets/site.js", encoding="utf-8").read()
    js = """const SRC=document.documentElement.outerHTML;document.querySelectorAll('img[data-i]').forEach(i=>i.src=I[i.dataset.i]);
const S=document.getElementById('choix'),CADRE=document.body.classList.contains('dedans');let ici=decodeURIComponent(location.hash.slice(1))||'p';
function go(h){let [p,a]=h.split('--');if(!document.querySelector('.pg[data-p="'+p+'"]')){const m=document.getElementById('absent');m.hidden=false;clearTimeout(m.t);m.t=setTimeout(()=>m.hidden=true,3500);return}ici=h;document.querySelectorAll('.pg').forEach(e=>e.hidden=e.dataset.p!==p);S.value=p;const t=a&&document.getElementById(h);t?t.scrollIntoView():scrollTo({top:0,behavior:'instant'})}
function va(h){if(CADRE){go(h);parent.postMessage({page:ici.split('--')[0]},'*')}else location.hash=h}
document.addEventListener('click',e=>{const l=e.target.closest('a[href^="#"]');if(l){e.preventDefault();va(decodeURIComponent(l.getAttribute('href').slice(1)))}});
addEventListener('hashchange',()=>go(decodeURIComponent(location.hash.slice(1))||'p'));
/* Vue téléphone ou ordinateur : la même page dans un cadre à la bonne largeur, pour que le site réagisse comme sur l'autre écran */
const V=document.getElementById('vue'),large=()=>innerWidth>800;let cadre=null;
const taille=()=>{if(!cadre)return;const h=innerHeight-document.querySelector('.barre').offsetHeight,tel=V.querySelector(':checked').value==='tel',l=tel?390:1280,z=tel?1:innerWidth/1280;cadre.style.cssText='width:'+l+'px;height:'+(tel?Math.min(844,h-32):h/z)+'px;transform:scale('+z+')'+(tel?';margin:16px auto;border-radius:36px;box-shadow:0 0 0 8px #0d1112':'')};
const vue=()=>{const autre=(V.querySelector(':checked').value==='tel')===large();document.body.classList.toggle('encadre',autre);cadre?.remove();cadre=null;if(!autre){go(ici);return}cadre=document.createElement('iframe');cadre.title='Le site sur un autre écran';cadre.srcdoc='<!DOCTYPE html>'+SRC.replaceAll('calc(100svh - 54px)','100svh').replace(/<body[^>]*>/,'<body class="dedans" data-ici="'+ici+'">');document.body.append(cadre);taille()};
S.onchange=()=>{if(cadre){ici=S.value;cadre.contentWindow.postMessage({va:ici},'*')}else va(S.value)};
addEventListener('message',e=>{if(CADRE&&e.source===parent&&e.data?.va)go(e.data.va);else if(cadre&&e.source===cadre.contentWindow&&e.data?.page){ici=e.data.page;S.value=ici}});
if(CADRE)ici=document.body.dataset.ici;else{V.querySelector(large()?'[value=ordi]':'[value=tel]').checked=true;V.addEventListener('change',vue);addEventListener('resize',taille)}
go(ici);"""
    assert js.count("||'p'") == 2
    js = js.replace("||'p'", "||'" + depart + "'")
    with open(sortie, "w", encoding="utf-8") as fh:
        fh.write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                 f'''<meta name="robots" content="noindex"><title>{titre}</title><meta name="claude:search" content="{build.esc(resume)}"><style>{css}</style></head><body>'''
                 f'<div class="barre"><label for="choix" class="cache">{texte}</label><select id="choix">{choix}</select>'
                 f'<fieldset id="vue"><legend class="cache">Taille d\'écran</legend><label><input type="radio" name="vue" value="tel">Téléphone</label><label><input type="radio" name="vue" value="ordi">Ordinateur</label></fieldset></div>'
                 f'{corps}<div id="absent" role="status" hidden>Cette page n\'est pas dans l\'aperçu.</div><script>const I={json.dumps(images)};{js}\n{site_js}</script></body></html>')
    print(f"OK : {sortie}, {len(choisies)} pages")
    build.APERCU = False
    build.build()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
