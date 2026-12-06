import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"BP Category Calculator" in response.data


def test_home_page_has_form_fields(client):
    response = client.get("/")
    assert b'id="systolic"' in response.data
    assert b'id="diastolic"' in response.data


def test_post_low_bp(client):
    response = client.post("/", data={"systolic": "80", "diastolic": "50"})
    assert response.status_code == 200
    assert b"Low Blood Pressure" in response.data


def test_post_ideal_bp(client):
    response = client.post("/", data={"systolic": "110", "diastolic": "70"})
    assert response.status_code == 200
    assert b"Ideal Blood Pressure" in response.data


def test_post_prehigh_bp(client):
    response = client.post("/", data={"systolic": "130", "diastolic": "85"})
    assert response.status_code == 200
    assert b"Pre-High Blood Pressure" in response.data


def test_post_high_bp(client):
    response = client.post("/", data={"systolic": "150", "diastolic": "95"})
    assert response.status_code == 200
    assert b"High Blood Pressure" in response.data


def test_post_pulse_pressure_shown(client):
    response = client.post("/", data={"systolic": "120", "diastolic": "80"})
    assert response.status_code == 200
    assert b"Pulse Pressure" in response.data
    assert b"40 mmHg" in response.data


def test_post_invalid_systolic_too_high(client):
    response = client.post("/", data={"systolic": "200", "diastolic": "80"})
    assert response.status_code == 200
    assert b"Systolic must be between" in response.data


def test_post_invalid_diastolic_too_high(client):
    response = client.post("/", data={"systolic": "120", "diastolic": "110"})
    assert response.status_code == 200
    assert b"Diastolic must be between" in response.data


def test_post_systolic_not_greater_than_diastolic(client):
    response = client.post("/", data={"systolic": "80", "diastolic": "80"})
    assert response.status_code == 200
    assert b"Systolic must be greater than Diastolic" in response.data


def test_post_non_numeric_input(client):
    response = client.post("/", data={"systolic": "abc", "diastolic": "80"})
    assert response.status_code == 200
    assert b"valid numbers" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"


def test_metrics_endpoint(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    data = response.get_json()
    assert "request_count" in data
    assert "calculation_count" in data
    assert "categories" in data


def test_metrics_calculation_count_increments(client):
    client.get("/metrics")
    before = client.get("/metrics").get_json()["calculation_count"]
    client.post("/", data={"systolic": "110", "diastolic": "70"})
    after = client.get("/metrics").get_json()["calculation_count"]
    assert after == before + 1
