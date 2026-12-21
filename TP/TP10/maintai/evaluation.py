"""Comparer les décisions sur les mêmes observations."""

from sklearn.metrics import average_precision_score, roc_auc_score

from maintai.config import get_settings
from maintai.data import load_data, split
from maintai.train import build_model


def matrice_confusion(y_vrai, proba, seuil):
    compte = {"tp": 0, "fp": 0, "tn": 0, "fn": 0}
    for y, p in zip(y_vrai, proba, strict=True):
        cle = ("tp" if y else "fp") if p >= seuil else ("fn" if y else "tn")
        compte[cle] += 1
    return compte


def metriques(m):
    def ratio(a, b):
        return round(a / b, 3) if b else 0.0

    tp, fp, fn = m["tp"], m["fp"], m["fn"]
    return {
        "precision": ratio(tp, tp + fp),
        "rappel": ratio(tp, tp + fn),
        "f1": ratio(2 * tp, 2 * tp + fp + fn),
    }


def cout(m, cout_panne=10000, cout_alerte=1500):
    return m["fn"] * cout_panne + m["fp"] * cout_alerte


def meilleur_seuil(lignes):
    return min(lignes, key=lambda l: (l["cout"], -l["seuil"]))


def seuil_theorique(cout_panne=10000, cout_alerte=1500):
    return cout_alerte / (cout_panne + cout_alerte)


def tableau(y, p):
    lignes = []
    for i in range(5, 100, 5):
        m = matrice_confusion(y, p, i / 100)
        lignes.append(dict(seuil=i / 100, **m, **metriques(m), cout=cout(m)))
    return lignes


def main():
    train, test, yt, y = split(load_data(get_settings().data_path))
    model = build_model().fit(train, yt)
    p = model.predict_proba(test)[:, 1]
    lignes = tableau(y, p)
    print("AUC", roc_auc_score(y, p), "AP", average_precision_score(y, p))
    for row in lignes:
        print(row)
    print("Coût minimal", meilleur_seuil(lignes))
    print("F1 maximal", max(lignes, key=lambda row: row["f1"]))


if __name__ == "__main__":
    main()
