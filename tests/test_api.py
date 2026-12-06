from unittest.mock import Mock
import pytest
from app import create_app


@pytest.fixture
def mail():
    return Mock()


@pytest.fixture
def client(mail):
    app = create_app(":memory:", mail_client=mail)
    app.config["TESTING"] = True
    return app.test_client()


def make_user(client, email="s@x.com", role="student"):
    r = client.post("/api/users", json={"name": "S", "email": email,
                                         "password": "secret1", "role": role})
    return r.get_json()["id"]


def make_event(client, capacity=2, fee=100):
    r = client.post("/api/events", json={"title": "Fest", "date": "2026-12-20",
                                          "capacity": capacity, "fee": fee})
    return r.get_json()["id"]


def test_user_signup_and_login(client):
    make_user(client)
    ok = client.post("/api/login", json={"email": "s@x.com", "password": "secret1"})
    assert ok.status_code == 200 and "password_hash" not in ok.get_json()
    bad = client.post("/api/login", json={"email": "s@x.com", "password": "nope"})
    assert bad.status_code == 401


def test_invalid_user_is_400(client):
    r = client.post("/api/users", json={"name": "S", "email": "bad", "password": "secret1"})
    assert r.status_code == 400


def test_event_create_list_get_and_404(client):
    eid = make_event(client)
    assert len(client.get("/api/events").get_json()) == 1
    assert client.get(f"/api/events/{eid}").get_json()["title"] == "Fest"
    assert client.get("/api/events/999").status_code == 404


def test_registration_flow_sends_notifications(client, mail):
    uid, eid = make_user(client), make_event(client)
    r = client.post(f"/api/events/{eid}/register", json={"user_id": uid})
    assert r.status_code == 201 and r.get_json()["amount"] == 50.0
    mail.send_mail.assert_called_once()
    notes = client.get(f"/api/users/{uid}/notifications").get_json()
    assert len(notes) == 1


def test_registration_full_event_is_400(client):
    eid = make_event(client, capacity=1)
    first, second = make_user(client), make_user(client, "t@x.com")
    client.post(f"/api/events/{eid}/register", json={"user_id": first})
    r = client.post(f"/api/events/{eid}/register", json={"user_id": second})
    assert r.status_code == 400


def test_register_unknown_event_is_404(client):
    uid = make_user(client)
    assert client.post("/api/events/99/register", json={"user_id": uid}).status_code == 404


def test_reports_endpoints(client):
    uid, eid = make_user(client), make_event(client)
    client.post(f"/api/events/{eid}/register", json={"user_id": uid})
    summary = client.get(f"/api/reports/events/{eid}").get_json()
    assert summary["registered"] == 1 and summary["revenue"] == 50.0
    assert client.get("/api/reports/summary").get_json()["total_registrations"] == 1
    assert client.get("/api/reports/events/99").status_code == 404


def test_duplicate_registration_returns_409(client):
    uid, eid = make_user(client), make_event(client)
    client.post(f"/api/events/{eid}/register", json={"user_id": uid})
    r = client.post(f"/api/events/{eid}/register", json={"user_id": uid})
    assert r.status_code == 409
