from app import app


def test_home():
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"FullFast Demo App" in response.data


def test_health():
    with app.test_client() as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json == {"status": "healthy"}


def test_version():
    with app.test_client() as client:
        response = client.get("/api/version")
        assert response.status_code == 200
        assert response.json["version"] == "1.0.0"


def test_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "validation")

    with app.test_client() as client:
        response = client.get("/api/status")
        assert response.json["environment"] == "validation"


def test_secret_not_exposed(monkeypatch):
    secret = "synthetic-test-secret"
    monkeypatch.setenv("DEMO_SECRET", secret)

    with app.test_client() as client:
        response = client.get("/api/status")

        assert response.json["secret_configured"] is True
        assert secret.encode() not in response.data
        assert secret.encode() not in client.get("/").data


def test_secret_missing(monkeypatch):
    monkeypatch.delenv("DEMO_SECRET", raising=False)

    with app.test_client() as client:
        response = client.get("/api/status")
        assert response.json["secret_configured"] is False


def test_invalid_route():
    with app.test_client() as client:
        response = client.get("/invalid-route")
        assert response.status_code == 404
