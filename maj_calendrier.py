#!/usr/bin/env python3
"""Recopie le calendrier du projet LF dans data/calendrier.json, limité à la Belgique, la France et l'Europe proche.

Lancer : python3 maj_calendrier.py /chemin/calendrier-competitions-naturelles.json, puis python3 build.py
"""
import json
import sys

PAYS = {"Belgique", "France", "Monaco", "Pays-Bas", "Allemagne", "Royaume-Uni", "Irlande", "Espagne", "Italie",
        "Luxembourg"}
CHAMPS = ["id", "federation_id", "nom", "date_debut", "date_fin", "ville", "pays", "niveau",
          "statut_information", "source_url", "precision_date"]


def main(source):
    projet = json.load(open(source, encoding="utf-8"))
    shows = [{c: s.get(c, "") for c in CHAMPS} for s in projet["shows_2027"] if s["pays"] in PAYS and s["date_debut"]]
    ids = {s["federation_id"] for s in shows}
    federations = [{"id": f["id"], "nom": f["nom"]} for f in projet["federations"] if f["id"] in ids]
    manquantes = ids - {f["id"] for f in federations}
    if manquantes:
        sys.exit(f"Fédérations absentes du fichier projet : {sorted(manquantes)}")
    out = {"genere_le": projet["genere_le"], "source": "calendrier-competitions-naturelles.json (projet LF)",
           "federations": federations, "shows": shows}
    with open("data/calendrier.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"OK : {len(shows)} shows, {len(federations)} fédérations, relevé du {out['genere_le']}")


if __name__ == "__main__":
    main(sys.argv[1])
