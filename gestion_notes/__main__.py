"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import ecart, mediane, moyenne_promo, taux_reussite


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
    etudiants = {}
    for nom, notes in lire_csv(args.fichier).items():
        if not notes:
            print(f"Avertissement : {nom} n'a aucune note et est ignoré.", file=sys.stderr)
        else:
            etudiants[nom] = notes

    lignes = classer(etudiants, par=args.tri)
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy)}  {statut}")
    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")

    # Affichage des statistiques de la promotion
    moyennes = [moy for _, _, moy in lignes]
    if moyennes:
        print("\nStatistiques :")
        print(f"  Moyenne promo : {moyenne_promo(moyennes):.2f}")
        print(f"  Médiane       : {mediane(moyennes):.2f}")
        print(f"  Écart         : {ecart(moyennes):.2f}")
        print(f"  Taux réussite : {taux_reussite(moyennes):.1f}%")


if __name__ == "__main__":
    main()
