"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Moyenne arithmétique ou pondérée d'une liste de notes sur 20."""
    if not notes:
        raise ValueError("La liste de notes ne peut pas être vide.")

    if coefficients is not None:
        if len(notes) != len(coefficients):
            raise ValueError("Le nombre de notes et de coefficients doit être identique.")
        if any(c < 0 for c in coefficients):
            raise ValueError("Les coefficients doivent être positifs.")
        if sum(coefficients) == 0:
            raise ValueError("La somme des coefficients ne peut pas être nulle.")
        total = sum(n * c for n, c in zip(notes, coefficients, strict=True))
        return round(total / sum(coefficients), 2)

    return round(sum(notes) / len(notes), 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m < 18:
        return "Très bien"
    return "Excellent"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10
