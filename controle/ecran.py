#!/usr/bin/env python3
"""Contrôle d'écran : chaque page est ouverte dans le moteur de Safari (WebKit) et dans Chrome, à la taille d'un iPhone
et d'un ordinateur, et défilée comme avec le pouce.

Pourquoi : Leni regarde le site sur iPhone, donc dans Safari, et les deux moteurs ne dessinent pas toujours pareil.
Le 26/12/2026, deux défauts sont arrivés jusqu'à lui : un titre passait derrière une photo (Safari seulement), et l'estrade
du posing était écrasée (tous les navigateurs, après un changement de mise en page que personne n'avait regardé).
À chaque arrêt du défilement, le contrôle vérifie :
  - qu'aucune ligne de texte n'est recouverte ou rognée par autre chose,
  - que chaque bouton reçoit bien le doigt,
  - que rien ne sort de l'écran en largeur,
  - qu'aucune photo en pied n'est affichée écrasée.
  - qu'aucune photo n'est étirée : boîte aux proportions différentes du fichier, sans object-fit. Les photos d'un onglet
    fermé ou d'un bloc replié sont jugées sur leurs règles (ajout du 26/12/2026 : des photos de dos 720×854 dans une
    boîte 3:4, vues par Leni dans un onglet que le contrôle n'ouvrait pas).
Il passe deux fois : la page comme elle arrive, puis tous les blocs dépliés et le dernier onglet de chaque groupe.

    python3 build.py && python3 controle/ecran.py                  le site construit (_site), toutes les pages
    python3 controle/ecran.py --apercu sortie.html                 le fichier d'aperçu que Leni ouvre
    python3 controle/ecran.py --pages / /a-propos/ --tailles 440x841
                                                                   (une page inconnue arrête tout, code 2 : pas de « bon » sur une page jamais affichée)
    python3 controle/ecran.py --captures dossier                   garde une image de chaque défaut vu dans Safari
    python3 controle/ecran.py --compare                            en plus : mêmes blocs mesurés dans Chrome et dans Safari

Finit par « ÉCRAN : TOUT EST BON » (code 0) ou la liste des défauts (code 1). Sans le moteur de Safari : code 2, rien n'est validé.
Installation, une fois par machine (Debian ou Ubuntu, en root) :
    apt-get install -y --no-install-recommends gir1.2-webkit2-4.1 gir1.2-gtk-3.0 python3-gi python3-gi-cairo xvfb
Chrome passe par Playwright (node). Ce n'est pas un vrai iPhone : même moteur, autre machine. Le dire à Leni tant qu'il
n'a pas regardé lui-même.
"""
import argparse
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
DEPOT = os.path.dirname(ICI)
SITE = os.path.join(DEPOT, "_site")
# 440x841 : iPhone 17 Pro Max dans la visionneuse de l'app Claude (mesuré sur une capture de Leni, 26/12/2026) ;
# 390x664 et 375x548 : Safari avec ses barres ; 320x568 : le plus petit écran ; 1280x800 : ordinateur.
TAILLES = ["440x841", "390x664", "375x548", "320x568", "1280x800"]
INSTALL = "apt-get install -y --no-install-recommends gir1.2-webkit2-4.1 gir1.2-gtk-3.0 python3-gi python3-gi-cairo xvfb"
# Défauts acceptés : (clé du défaut, expression cherchée dans sa ligne, raison). Rien ne s'ajoute ici sans avoir regardé l'écran.
ACCEPTES = []
ETATS = ["defaut", "deplie"]


def moteur(fichier):
    """Partie WebKit : ouvre les pages une à une et joue dans-la-page.js. Lancée par ce même script, sous xvfb."""
    import gi
    gi.require_version("Gtk", "3.0")
    gi.require_version("WebKit2", "4.1")
    from gi.repository import GLib, Gtk, WebKit2

    job = json.load(open(fichier, encoding="utf-8"))
    W, H = job["W"], job["H"]
    code = open(job["js"], encoding="utf-8").read()
    releve = open(job["releve"], encoding="utf-8").read() if job.get("releve") else None
    win = Gtk.Window()
    win.set_decorated(False)
    win.set_default_size(W, H)
    ctx = WebKit2.WebContext.new_ephemeral()
    ctx.set_cache_model(WebKit2.CacheModel.DOCUMENT_VIEWER)  # sinon l'ancienne feuille de style ressort du cache
    view = WebKit2.WebView.new_with_context(ctx)
    st = view.get_settings()
    if W < 900:
        st.set_user_agent("Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 "
                          "(KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1")
    st.set_enable_smooth_scrolling(False)
    win.add(view)
    win.show_all()
    win.resize(W, H)
    etat = {"gen": None, "attend_page": False, "jeton": 0}

    def suite(val=None):
        try:
            op = etat["gen"].send(val)
        except StopIteration:
            Gtk.main_quit()
            return
        etat["jeton"] += 1
        jeton = etat["jeton"]
        if op[0] == "attends":
            GLib.timeout_add(op[1], lambda: (suite(), False)[1])
        elif op[0] == "ouvre":
            etat["attend_page"] = True

            def trop_long():
                if etat["attend_page"] and etat["jeton"] == jeton:
                    etat["attend_page"] = False
                    suite("trop long")
                return False
            GLib.timeout_add_seconds(25, trop_long)
            view.load_uri(op[1])
        elif op[0] == "js":
            def fini(v, res, _):
                try:
                    out = v.evaluate_javascript_finish(res).to_string()
                except Exception as e:  # noqa
                    out = "ERR " + str(e)
                suite(out)
            view.evaluate_javascript(op[1], -1, None, None, None, fini, None)
        elif op[0] == "image":
            def fini(v, res, _):
                try:
                    v.get_snapshot_finish(res).write_to_png(op[1])
                except Exception as e:  # noqa
                    print("ERR image", op[1], e, file=sys.stderr)
                suite()
            view.get_snapshot(WebKit2.SnapshotRegion.VISIBLE, WebKit2.SnapshotOptions.NONE, None, fini, None)

    def charge(v, ev):
        if ev == WebKit2.LoadEvent.FINISHED and etat["attend_page"]:
            etat["attend_page"] = False
            suite("ok")

    def deroule():
        courant = None
        for p in job["pages"]:
            if p["url"] != courant:
                yield ("ouvre", p["url"])
                courant = p["url"]
                yield ("attends", 900)
            if p.get("ancre"):
                yield ("js", "location.hash=%s;''" % json.dumps(p["ancre"]))
                yield ("attends", 600)
            yield ("attends", 600)
            if releve:
                r = yield ("js", releve)
                print(json.dumps({"nom": p["nom"], "taille": "%dx%d" % (W, H), "releve": r}), flush=True)
                continue
            yield ("js", "window.__lfEtat=%s;''" % json.dumps(job.get("etat", "defaut")))
            yield ("js", code + ";''")
            r = ""
            for _ in range(400):
                yield ("attends", 300)
                r = yield ("js", "window.__lf||''")
                if r:
                    break
            try:
                res = json.loads(r)
            except Exception:
                res = {"erreur": "pas de résultat : " + (r or "")[:200]}
            if job.get("captures") and not res.get("erreur"):
                vus = [d for cle in ("couverts", "boutonsCaches", "photos", "hors") for d in res.get(cle, [])][:3]
                for i, d in enumerate(vus):
                    yield ("js", "scrollTo({top:%d,behavior:'instant'});''" % max(0, d.get("y", 0) - H // 2))
                    yield ("attends", 500)
                    f = os.path.join(job["captures"], "%dx%d-%s-%s-%d.png" % (W, H, job.get("etat", "defaut"), re.sub(r"\W+", "_", p["nom"]).strip("_") or "accueil", i + 1))
                    yield ("image", f)
                    d["image"] = f
            print(json.dumps({"nom": p["nom"], "taille": "%dx%d" % (W, H), "etat": job.get("etat", "defaut"), "res": res}), flush=True)
            if job.get("etat", "defaut") != "defaut":
                courant = None  # la page suivante repart d'un état neuf

    view.connect("load-changed", charge)
    etat["gen"] = deroule()
    GLib.timeout_add(300, lambda: (suite(), False)[1])
    GLib.timeout_add_seconds(job.get("limite", 900), Gtk.main_quit)
    Gtk.main()


def python_webkit():
    essai = "import gi; gi.require_version('Gtk','3.0'); gi.require_version('WebKit2','4.1'); from gi.repository import WebKit2"
    for py in ("/usr/bin/python3.12", "/usr/bin/python3", sys.executable):
        try:
            if os.path.exists(py) and subprocess.run([py, "-c", essai], capture_output=True, timeout=60).returncode == 0:
                return py
        except Exception:
            pass
    return None


def port_libre():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def pages_du_site():
    out = []
    for dossier, _, fichiers in os.walk(SITE):
        if "index.html" in fichiers:
            rel = os.path.relpath(dossier, SITE)
            out.append("/" if rel == "." else "/" + rel.replace(os.sep, "/") + "/")
    return sorted(out)


def pages_de_l_apercu(fichier):
    html = open(fichier, encoding="utf-8").read()
    return list(dict.fromkeys(re.findall(r'class="pg"[^>]*data-p="([^"]+)"', html) or re.findall(r'data-p="([^"]+)"', html)))


def lance(py, jobs, par=3):
    """Safari : un processus WebKit par taille d'écran et par état, quelques-uns à la fois. Rend les lignes JSON de tous."""
    lignes, en_cours, attente = [], [], list(jobs)
    while attente or en_cours:
        while attente and len(en_cours) < par:
            job = attente.pop(0)
            f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
            json.dump(job, f)
            f.close()
            cmd = ["xvfb-run", "-a", "-s", "-screen 0 %dx%dx24" % (max(1400, job["W"] + 40), max(1000, job["H"] + 40)),
                   py, os.path.abspath(__file__), "--moteur", f.name]
            sortie = open(f.name + ".out", "w+", encoding="utf-8")  # un fichier, pas un tuyau : un gros relevé le boucherait
            en_cours.append((subprocess.Popen(cmd, stdout=sortie, stderr=subprocess.DEVNULL), f.name, sortie))
        for item in list(en_cours):
            proc, nom, sortie = item
            if proc.poll() is None:
                continue
            sortie.seek(0)
            for l in sortie.read().splitlines():
                try:
                    lignes.append(json.loads(l))
                except Exception:
                    pass
            sortie.close()
            os.unlink(nom)
            os.unlink(nom + ".out")
            en_cours.remove(item)
        time.sleep(0.3)
    return lignes


def chrome(mode, cibles, W, H, script, etat="defaut"):
    """Chrome : joue le même script par Playwright. Rend {nom de page: résultat}, ou None si Chrome ne tourne pas ici."""
    if not shutil.which("node"):
        return None
    d = tempfile.mkdtemp(prefix="lf-ecran-")
    try:
        json.dump([[c["nom"], c["url"], c.get("ancre", "")] for c in cibles], open(os.path.join(d, "pages.json"), "w", encoding="utf-8"))
        r = subprocess.run(["node", os.path.join(ICI, "chrome.js"), mode, os.path.join(d, "pages.json"), str(W), str(H), script, os.path.join(d, "sortie.json"), etat],
                           capture_output=True, text=True, timeout=1500)
        if r.returncode != 0:
            print("CHROME N'A PAS TOURNÉ : " + (r.stderr or "").strip()[-300:])
            return None
        return json.load(open(os.path.join(d, "sortie.json"), encoding="utf-8"))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def accepte(cle, ligne):
    return any(c == cle and re.search(expr, ligne) for c, expr, _raison in ACCEPTES)


LIBELLES = {"couverts": "TEXTE CACHÉ", "boutonsCaches": "BOUTON CACHÉ", "photos": "PHOTO ÉCRASÉE", "etirees": "PHOTO ÉTIRÉE",
            "hors": "TEXTE HORS ÉCRAN", "debords": "DÉBORDE"}


def rapport(moteur_nom, vus, tailles, etats, noms):
    """Imprime une ligne par page et rend le nombre de défauts. vus : {(taille, état, page): résultat}."""
    total = 0
    for t, e in [(t, e) for t in tailles for e in etats]:
        tete = "%-7s %s%s" % (moteur_nom, t, "" if e == "defaut" else " déplié")
        for n in noms:
            r = vus.get((t, e, n))
            if r is None or r.get("erreur"):
                print("%-24s %-42s PAS CONTRÔLÉE : %s" % (tete, n, (r or {}).get("erreur", "aucun résultat")[:160]))
                total += 1
                continue
            sorties = []
            for cle, lib in LIBELLES.items():
                for d in r.get(cle, []):
                    if cle == "couverts":
                        ligne = "« %s » (%s) sous %s, %s points, à %d px du haut" % (d["texte"], d["dans"], d["par"], d["points"], d["y"])
                    elif cle == "boutonsCaches":
                        ligne = "« %s » (%s) : le doigt tombe sur %s, à %d px du haut" % (d["texte"].replace("\n", " "), d["bouton"], d["par"], d["y"])
                    elif cle == "photos":
                        ligne = "%s (%s) affichée à %d px de haut, à %d px du haut" % (d["photo"], d["dans"], d["hauteur"], d["y"])
                    elif cle == "etirees":
                        ligne = "%s (%s), %s : fichier %s (largeur sur hauteur %s), boîte %s, sans object-fit" % (d["photo"], d["dans"], d["ou"], d["fichier"], d["vrai"], d["boite"])
                    elif cle == "hors":
                        ligne = "« %s » (%s) va jusqu'à %d px, à %d px du haut" % (d["texte"], d["dans"], d["bord"], d["y"])
                    else:
                        ligne = "%s (page large de %d px)" % (d, r["largeur"])
                    if accepte(cle, ligne):
                        continue
                    if isinstance(d, dict) and d.get("image"):
                        ligne += "  → " + d["image"]
                    sorties.append("      %-16s %s" % (lib, ligne))
            if sorties:
                print("%-24s %-42s %d DÉFAUT(S)" % (tete, n, len(sorties)))
                print("\n".join(sorties[:12]))
                if len(sorties) > 12:
                    print("      … et %d autres" % (len(sorties) - 12))
                total += len(sorties)
            else:
                print("%-24s %-42s bon (%d textes, %d points, %d boutons, %d px de haut)" % (tete, n, r["textes"], r["points"], r["boutons"], r["hauteur"]))
    return total


def compare(py, cibles, tailles):
    """Mesure les mêmes blocs dans Chrome et dans Safari et sort ceux qui n'ont pas la même taille."""
    ecarts = 0
    for t in tailles:
        W, H = (int(x) for x in t.split("x"))
        cr = chrome("releve", cibles, W, H, os.path.join(ICI, "releve.js"))
        if cr is None:
            print("COMPARAISON SAUTÉE (%s) : Chrome ne tourne pas ici" % t)
            continue
        job = {"W": W, "H": H, "js": os.path.join(ICI, "dans-la-page.js"), "releve": os.path.join(ICI, "releve.js"), "pages": cibles}
        safari = {l["nom"]: json.loads(l["releve"]) for l in lance(py, [job]) if l.get("releve", "").startswith("{")}
        for c in cibles:
            p = c["nom"]
            a, b = safari.get(p), cr.get(p)
            if not a or not b or "els" not in b:
                print("%-24s %-42s PAS MESURÉE" % ("Les deux " + t, p))
                ecarts += 1
                continue
            ea, eb = {e[0]: e for e in a["els"]}, {e[0]: e for e in b["els"]}
            marques = [k for k in ea if k in eb and (abs(ea[k][3] - eb[k][3]) > max(8, .04 * eb[k][3]) or abs(ea[k][4] - eb[k][4]) > max(30, .12 * eb[k][4]))]
            causes = [k for k in marques if not any(m != k and m.startswith(k + ">") for m in marques)]
            # Une ligne de texte qui casse un mot plus tôt ne compte pas : on garde les blocs dont la taille change vraiment.
            # Pas les morceaux de phrase (un lien sur deux lignes), ni la largeur des colonnes d'un tableau, que chaque moteur répartit à sa façon.
            def vrai(k):
                if ea[k][5] or eb[k][5]:
                    return False
                cellule = re.match(r"t[dh]\b", k.split(">")[-1])
                return abs(ea[k][4] - eb[k][4]) > max(60, .3 * eb[k][4]) or (not cellule and abs(ea[k][3] - eb[k][3]) > max(40, .15 * eb[k][3]))
            gros = [k for k in causes if vrai(k)]
            if gros:
                print("%-24s %-42s %d BLOC(S) DIFFÉRENT(S) ENTRE CHROME ET SAFARI" % ("Les deux " + t, p, len(gros)))
                for k in gros[:8]:
                    print("      %s : Safari %dx%d, Chrome %dx%d" % (">".join(k.split(">")[-2:]), ea[k][3], ea[k][4], eb[k][3], eb[k][4]))
                ecarts += len(gros)
            else:
                print("%-24s %-42s mêmes blocs (%d mesurés, %d petits écarts de texte)" % ("Les deux " + t, p, len(ea), len(causes)))
    return ecarts


def main():
    ap = argparse.ArgumentParser(description="Contrôle d'écran dans le moteur de Safari et dans Chrome")
    ap.add_argument("--apercu", help="fichier d'aperçu (apercu.py ou apercu-prive.sh) au lieu du site construit")
    ap.add_argument("--pages", nargs="*", help="pages à contrôler (défaut : toutes)")
    ap.add_argument("--tailles", nargs="*", default=TAILLES)
    ap.add_argument("--etats", nargs="*", default=ETATS, help="defaut = la page comme elle arrive ; deplie = blocs ouverts, dernier onglet")
    ap.add_argument("--moteurs", nargs="*", default=["safari", "chrome"])
    ap.add_argument("--captures", help="dossier où garder une image de chaque défaut vu dans Safari")
    ap.add_argument("--compare", action="store_true", help="comparer aussi la taille des blocs entre Chrome et Safari")
    a = ap.parse_args()

    py = python_webkit()
    if "safari" in a.moteurs and (not py or not shutil.which("xvfb-run")):
        print("ÉCRAN : MOTEUR DE SAFARI ABSENT, RIEN N'EST VALIDÉ. À installer une fois (root) :\n    " + INSTALL)
        return 2
    if a.captures:
        os.makedirs(a.captures, exist_ok=True)
    serveur = None
    try:
        if a.apercu:
            fichier = os.path.abspath(a.apercu)
            dedans = pages_de_l_apercu(fichier)
            # Une page se demande par son chemin (/a-propos/) ou par sa clé dans l'aperçu (p-a-propos).
            noms = [("p" + n.rstrip("/").replace("/", "-")) if n.startswith("/") else n for n in a.pages] if a.pages else dedans
            absentes = [n for n in noms if n not in dedans]
            if absentes:
                print("ÉCRAN : PAGE(S) ABSENTE(S) DE L'APERÇU, RIEN N'EST VALIDÉ : %s\n    pages de ce fichier : %s" % (" ".join(absentes), " ".join(dedans)))
                return 2
            cibles = [{"nom": n, "url": "file://" + fichier, "ancre": "#" + n} for n in noms]
        else:
            if not os.path.isdir(SITE):
                print("ÉCRAN : pas de dossier _site. Lancer d'abord : python3 build.py")
                return 2
            port = port_libre()
            serveur = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "--directory", SITE],
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(0.8)
            dedans = pages_du_site()
            noms = a.pages or dedans
            absentes = [n for n in noms if n not in dedans]
            if absentes:
                print("ÉCRAN : PAGE(S) ABSENTE(S) DU SITE CONSTRUIT, RIEN N'EST VALIDÉ : %s\n    pages du site : %s" % (" ".join(absentes), " ".join(dedans)))
                return 2
            cibles = [{"nom": n, "url": "http://127.0.0.1:%d%s" % (port, n)} for n in noms]
        script = os.path.join(ICI, "dans-la-page.js")
        total, faits = 0, []
        if "safari" in a.moteurs:
            jobs = []
            for t in a.tailles:
                W, H = (int(x) for x in t.split("x"))
                for e in a.etats:
                    jobs.append({"W": W, "H": H, "etat": e, "js": script, "pages": cibles, "captures": a.captures})
            vus = {(l["taille"], l.get("etat", "defaut"), l["nom"]): l["res"] for l in lance(py, jobs) if "res" in l}
            total += rapport("Safari", vus, a.tailles, a.etats, noms)
            faits.append("Safari")
        if "chrome" in a.moteurs:
            def un(c):
                W, H = (int(x) for x in c[0].split("x"))
                return c, chrome("controle", cibles, W, H, script, c[1])
            with ThreadPoolExecutor(max_workers=3) as ex:
                tous = list(ex.map(un, [(t, e) for t in a.tailles for e in a.etats]))
            if any(r is None for _, r in tous):
                print("CHROME SAUTÉ : node ou Playwright absent. Safari reste le contrôle qui compte.")
            else:
                vus = {(t, e, n): res for (t, e), r in tous for n, res in r.items()}
                total += rapport("Chrome", vus, a.tailles, a.etats, noms)
                faits.append("Chrome")
        if a.compare and "safari" in a.moteurs:
            total += compare(py, cibles, [t for t in a.tailles if t in ("440x841", "1280x800")] or a.tailles[:1])
        if total:
            print("ÉCRAN : %d DÉFAUT(S) À REGARDER" % total)
        else:
            print("ÉCRAN : TOUT EST BON (%s, %d pages, %d tailles, %d états)" % (" et ".join(faits), len(noms), len(a.tailles), len(a.etats)))
        return 1 if total else 0
    finally:
        if serveur:
            serveur.terminate()


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--moteur":
        moteur(sys.argv[2])
    else:
        sys.exit(main())
