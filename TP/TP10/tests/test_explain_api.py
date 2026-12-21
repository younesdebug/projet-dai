from maintai.api.main import state
from tests.test_explain import NORMAL

HEADERS = {"X-API-Key": "test-key"}


def test_unauthenticated(client):
    assert client.post("/v1/explain", json=NORMAL).status_code == 401


def test_explication(client):
    p = client.post("/v1/predict", headers=HEADERS, json=NORMAL).json()
    r = client.post("/v1/explain", headers=HEADERS, json=NORMAL).json()
    assert round(r["failure_probability"], 4) == p["failure_probability"]


def test_limites(client):
    assert (
        client.post(
            "/v1/explain", headers=HEADERS, json=dict(NORMAL, load_pct=130)
        ).status_code
        == 422
    )


def test_absent(client, monkeypatch):
    monkeypatch.setitem(state, "predictor", None)
    assert client.post("/v1/explain", headers=HEADERS, json=NORMAL).status_code == 503
