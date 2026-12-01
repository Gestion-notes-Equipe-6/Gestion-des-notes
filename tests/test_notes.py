import pytest

from gestion_notes.notes import admis, mention, moyenne


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)

def test_moyenne_vide():
    with pytest.raises(ValueError):
        moyenne([])

def test_moyenne_ponderee():
    # Exemple : 10 (coeff 1) et 20 (coeff 2) -> (10 + 40) / 3 = 16.67
    assert moyenne([10, 20], [1, 2]) == 16.67


def test_moyenne_ponderee_longueurs_differentes():
    with pytest.raises(ValueError):
        moyenne([10, 15], [1, 2, 3])

def test_mention_excellent():
    assert mention(18) == "Excellent"
    assert mention(19.5) == "Excellent"
    assert mention(17.99) == "Très bien"
def test_moyenne_coefficient_negatif():
    with pytest.raises(ValueError):
        moyenne([10, 15], [2, -1])
