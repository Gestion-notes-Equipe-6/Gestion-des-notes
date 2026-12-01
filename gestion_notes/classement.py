"""Classement des étudiants par moyenne ou par nom."""
from .notes import moyenne


def classer(etudiants, par="moyenne"):
    """Renvoie une liste de (rang, nom, moyenne), du meilleur au moins bon.

    En cas d'égalité de moyenne, les noms sont classés par ordre alphabétique.
    """
    lignes = [(nom, moyenne(notes)) for nom, notes in etudiants.items()]
    if par == "nom":
        lignes.sort(key=lambda ligne: ligne[0])
    else:
        lignes.sort(key=lambda ligne: (-ligne[1], ligne[0]))
    return [(rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)]
