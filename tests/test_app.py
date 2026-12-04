from app.main import app


def get_client():
    app.config["TESTING"] = True
    return app.test_client()


def test_index_returns_200():
    response = get_client().get("/")
    assert response.status_code == 200
    assert "version" in response.get_json()


def test_health_is_ok():
    response = get_client().get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_info_has_settings():
    data = get_client().get("/info").get_json()
    assert set(data) == {"app_name", "version", "environment"}