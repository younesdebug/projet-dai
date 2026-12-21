import pytest

from maintai import __version__
from maintai.config import ROOT, get_settings


@pytest.mark.parametrize(
    "item",
    [
        __version__,
        "Limites",
        "Données",
        "coût",
        "rappel",
        "Seuil utilisé : " + str(get_settings().threshold).replace(".", ","),
    ],
)
def test_fiche(item):
    texte = (ROOT / "docs" / "model_card.md").read_text(encoding="utf-8")
    assert item in texte and "TODO" not in texte
