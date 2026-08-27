from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities():
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_monthly_average():
    response = client.get("/countries/Spain/Seville/January")
    assert response.status_code == 200
    assert response.json() == {"high": 61, "low": 41}


def test_unknown_country_returns_not_found():
    response = client.get("/countries/Atlantis")
    assert response.status_code == 404
    assert response.json() == {"detail": "Country not found"}


def test_unknown_city_returns_not_found():
    response = client.get("/countries/Spain/Atlantis/January")
    assert response.status_code == 404
    assert response.json() == {"detail": "City not found"}


def test_unknown_month_returns_not_found():
    response = client.get("/countries/Spain/Seville/Atlantis")
    assert response.status_code == 404
    assert response.json() == {"detail": "Month not found"}