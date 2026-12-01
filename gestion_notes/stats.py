"""Statistiques simples sur une liste de notes ou de moyennes."""
from .notes import admis


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    if not notes:
        return 0.0
    return round(max(notes) - min(notes), 2)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    if not notes:
        return 0.0
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return round(float(triees[milieu]), 2)
    return round((triees[milieu - 1] + triees[milieu]) / 2, 2)


def moyenne_promo(notes):
    """Moyenne arithmétique de la promotion."""
    if not notes:
        return 0.0
    return round(sum(notes) / len(notes), 2)


def taux_reussite(notes):
    """Pourcentage d'étudiants ayant la moyenne (>= 10)."""
    if not notes:
        return 0.0
    nb_admis = sum(1 for n in notes if admis(n))
    return round((nb_admis / len(notes)) * 100, 2)
