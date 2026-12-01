from gestion_notes.stats import ecart, mediane, moyenne_promo, taux_reussite


def test_ecart():
    assert ecart([8, 12, 17]) == 9
    assert ecart([]) == 0.0


def test_mediane():
    assert mediane([12, 8, 17]) == 12.0
    assert mediane([8, 10, 12, 14]) == 11.0
    assert mediane([]) == 0.0


def test_moyenne_promo():
    assert moyenne_promo([10, 15, 20]) == 15.0
    assert moyenne_promo([]) == 0.0


def test_taux_reussite():
    assert taux_reussite([12, 15, 8, 9]) == 50.0
    assert taux_reussite([10, 12, 14]) == 100.0
    assert taux_reussite([]) == 0.0
