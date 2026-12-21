"""Parcours local sans réseau, avec une clé temporaire et un journal isolé."""

import os
import secrets
import statistics
from time import perf_counter
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient


def main():
    with TemporaryDirectory() as tmp:
        os.environ["MAINTAI_API_KEY"] = secrets.token_urlsafe(32)
        os.environ["MAINTAI_LOG_DIR"] = tmp
        from maintai.api.main import app

        headers = {"X-API-Key": os.environ["MAINTAI_API_KEY"]}
        x = dict(
            temperature_c=72.5, vibration_mm_s=6.1, load_pct=85, runtime_hours=15000
        )
        with TestClient(app) as api:
            assert api.get("/health").json()["model_loaded"]
            assert api.post("/v1/predict", json=x).status_code == 401
            assert (
                api.post(
                    "/v1/predict", json=dict(x, load_pct=130), headers=headers
                ).status_code
                == 422
            )
            for t, v in [(45, 1), (72.5, 6.1)]:
                data = dict(x, temperature_c=t, vibration_mm_s=v)
                p = api.post("/v1/predict", json=data, headers=headers).json()
                e = api.post("/v1/explain", json=data, headers=headers).json()
                assert (
                    abs(e["failure_probability"] - p["failure_probability"]) < 0.000051
                )
                assert (
                    abs(e["base"] + sum(e["contributions"].values()) - e["logit"])
                    < 1e-8
                )
                print(data, p, e)
            for path in ["predict", "explain"]:
                times = []
                for _ in range(50):
                    start = perf_counter()
                    assert (
                        api.post("/v1/" + path, headers=headers, json=x).status_code
                        == 200
                    )
                    times.append(1000 * (perf_counter() - start))
                print(
                    path,
                    "médiane sur 50 appels (ms)",
                    round(statistics.median(times), 2),
                )
            print("Contrôles réussis, dont les refus 401 et 422.")


if __name__ == "__main__":
    main()
