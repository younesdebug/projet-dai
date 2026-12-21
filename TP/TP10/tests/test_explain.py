from math import exp

import pytest

from maintai.config import FEATURES, get_settings
from maintai.explain import contributions, importance_globale
from maintai.predict import Predictor

NORMAL = dict(zip(FEATURES, [60.0, 3.0, 60.0, 10000.0], strict=False))


@pytest.mark.parametrize("t", [25, 60, 72.5, 85])
def test_identite(trained_model, t):
    predictor = Predictor.load(get_settings())
    x = dict(NORMAL, temperature_c=t)
    r = contributions(predictor.model, x)
    assert 1 / (
        1 + exp(-r["base"] - sum(r["contributions"].values()))
    ) == pytest.approx(predictor.predict(x)["failure_probability"], abs=0.000051)
    values = list(map(abs, r["contributions"].values()))
    assert values == sorted(values, reverse=True)


def test_variables(trained_model):
    assert set(importance_globale(Predictor.load(get_settings()).model)) == set(
        FEATURES
    )
