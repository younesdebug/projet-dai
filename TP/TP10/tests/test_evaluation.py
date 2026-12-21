import pytest

from maintai.evaluation import (
    cout,
    matrice_confusion,
    meilleur_seuil,
    metriques,
    seuil_theorique,
    tableau,
)


@pytest.mark.parametrize(
    "y,p,case", [(0, 0.4, "tn"), (0, 0.5, "fp"), (1, 0.2, "fn"), (1, 0.5, "tp")]
)
def test_comptage(y, p, case):
    m = matrice_confusion([y], [p], 0.5)
    assert m[case] == sum(m.values()) == 1


def test_sans_alerte():
    assert metriques({"tp": 0, "fp": 0, "fn": 0}) == {
        "precision": 0,
        "rappel": 0,
        "f1": 0,
    }


def test_cout():
    assert cout({"fn": 17, "fp": 119}) == 348500


def test_egalite():
    assert meilleur_seuil([{"seuil": t, "cout": 0} for t in [0.3, 0.5]])["seuil"] == 0.5


def test_theorie():
    assert seuil_theorique() == pytest.approx(1500 / 11500)


def test_grille():
    assert [r["seuil"] for r in tableau([1], [0.4])] == [i / 20 for i in range(1, 20)]
