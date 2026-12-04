from app import create_app


def test_index_page(monkeypatch):
    monkeypatch.setenv("APP_NAME", "Test Service")
    monkeypatch.setenv("APP_ENV", "staging")
    monkeypatch.setenv("APP_VERSION", "2.1.0")

    client = create_app().test_client()
    response = client.get("/")

    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Test Service" in body
    assert "staging" in body
    assert "2.1.0" in body


def test_health_endpoint():
    client = create_app().test_client()
    response = client.get("/health")

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert "environment" in data
    assert "version" in data


def test_api_info_endpoint(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("APP_VERSION", "1.4.2")

    client = create_app().test_client()
    response = client.get("/api/info")

    assert response.status_code == 200
    data = response.get_json()
    assert data["environment"] == "production"
    assert data["version"] == "1.4.2"
    assert "hostname" in data
    assert isinstance(data["uptime_seconds"], (int, float))
    assert "timestamp" in data
