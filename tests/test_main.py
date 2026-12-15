from fastapi.testclient import TestClient

from app.main import MESSAGE, app

client = TestClient(app)


def test_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_shows_message():
    response = client.get("/")
    assert response.status_code == 200
    assert MESSAGE in response.text


def test_info_uses_app_version(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "sha-test123")
    data = client.get("/api/info").json()
    assert data["version"] == "sha-test123"
    assert data["message"] == MESSAGE


def test_add():
    response = client.get("/api/add", params={"a": 2, "b": 3})
    assert response.status_code == 200
<<<<<<< HEAD
    assert response.json()["result"] == 5
=======
    assert response.json()["result"] == 5 
>>>>>>> 011b1c95d592951157e99cde53bebc0018692bfd


def test_add_rejects_text():
    response = client.get("/api/add", params={"a": "hai", "b": 3})
    assert response.status_code == 422
