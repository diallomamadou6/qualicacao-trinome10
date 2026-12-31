import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def grade(humidite, moisies, ardoisees):
    lot = {"humidite": humidite, "moisies": moisies, "ardoisees": ardoisees}
    return client.post("/classer", json=lot).json()["grade"]


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.parametrize(
    ("lot", "attendu"),
    [
        ((7.0, 1.0, 1.0), "grade_1"),
        ((7.0, 3.0, 3.0), "grade_1"),  # borne incluse
        ((7.0, 4.0, 8.0), "grade_2"),  # borne incluse
        ((9.0, 1.0, 1.0), "hors_norme"),
    ],
)
def test_classement(lot, attendu):
    assert grade(*lot) == attendu


def test_donnee_invalide():
    r = client.post("/classer", json={"humidite": -1, "moisies": 1, "ardoisees": 1})
    assert r.status_code == 422


def test_ci_blocage_volontaire():
    assert 1 == 2
