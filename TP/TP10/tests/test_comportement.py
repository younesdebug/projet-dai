import pytest

from maintai.config import FEATURES, get_settings
from maintai.data import load_data, split
from maintai.predict import Predictor
from maintai.train import evaluate
from tests.test_explain import NORMAL

HAUSSES = dict(zip(FEATURES, [10, 3, 30, 7000], strict=False))


@pytest.mark.parametrize("variable", FEATURES)
def test_direction(trained_model, variable):
    p = Predictor.load(get_settings()).predict
    x = dict(NORMAL)
    x[variable] += HAUSSES[variable]
    assert p(x)["failure_probability"] > p(NORMAL)["failure_probability"]


def test_ordre(trained_model):
    p = Predictor.load(get_settings()).predict
    assert p(NORMAL) == p(dict(reversed(list(NORMAL.items()))))


def test_usure(trained_model):
    p = Predictor.load(get_settings())
    assert (
        p.predict(dict(zip(FEATURES, [85, 9, 95, 19000], strict=False)))[
            "failure_probability"
        ]
        >= get_settings().threshold
    )


def test_qualite(trained_model):
    s = get_settings()
    _, x, _, y = split(load_data(s.data_path))
    r = evaluate(Predictor.load(s).model, x, y, s.threshold)
    assert r["recall"] >= 0.80 and r["precision"] >= 0.35
