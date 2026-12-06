from app import create_app
from app.seed import seed_demo_data


def test_seed_adds_users_and_events_once():
    app = create_app(":memory:")
    assert seed_demo_data(app) is True
    client = app.test_client()
    assert len(client.get("/api/events").get_json()) == 3
    assert client.post("/api/login", json={"email": "student@demo.com", "password": "demo123"}).status_code == 200
    assert seed_demo_data(app) is False  # does not duplicate


def test_home_page_has_all_forms():
    html = create_app(":memory:").test_client().get("/").get_data(as_text=True)
    for element in ("signup-form", "login-form", "event-form", "events", "notifications", "report"):
        assert f'id="{element}"' in html
