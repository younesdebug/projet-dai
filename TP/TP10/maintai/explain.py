"""Décomposition additive du logit de la régression standardisée."""

import json
from math import exp

import pandas as pd

from maintai.config import FEATURES, get_settings
from maintai.predict import Predictor


def importance_globale(model):
    coefficients = model.named_steps["clf"].coef_[0]
    return dict(
        sorted(
            zip(FEATURES, map(float, coefficients), strict=True),
            key=lambda item: abs(item[1]),
            reverse=True,
        )
    )


def contributions(model, reading):
    clf = model.named_steps["clf"]
    if not hasattr(clf, "coef_"):
        raise ValueError("Explication linéaire indisponible pour ce modèle")
    x = pd.DataFrame([reading])[FEATURES]
    z = model.named_steps["scale"].transform(x)[0]
    terms = dict(zip(FEATURES, map(float, z * clf.coef_[0]), strict=True))
    base = float(clf.intercept_[0])
    logit = base + sum(terms.values())
    return {
        "base": base,
        "logit": logit,
        "failure_probability": 1 / (1 + exp(-logit)),
        "contributions": dict(
            sorted(terms.items(), key=lambda item: abs(item[1]), reverse=True)
        ),
    }


if __name__ == "__main__":
    model = Predictor.load(get_settings()).model
    print(json.dumps(importance_globale(model), indent=2))
    print(
        json.dumps(
            contributions(model, dict(zip(FEATURES, [72.5, 6.1, 85, 15000]))), indent=2
        )
    )
