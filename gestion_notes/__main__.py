"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    parser.add_argument(
        "--tri",
        choices=["moyenne", "nom"],
        default="moyenne",
        help="trier par moyenne (par défaut) ou par nom",
    )
    args = parser.parse_args(argv)

    lignes = classer(lire_csv(args.fichier), par=args.tri)
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}  {statut}")
    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if name == "main":
    main()