import threading
import pytest
from werkzeug.serving import make_server
from app import create_app


def test_home_page_is_served():
    r = create_app(":memory:").test_client().get("/")
    assert r.status_code == 200 and b"Campus Events" in r.data


@pytest.fixture
def live_url():
    app = create_app(":memory:")
    client = app.test_client()
    client.post("/api/events", json={"title": "Robotics Day", "date": "2026-12-20", "capacity": 5})
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}/"
    server.shutdown()


def test_selenium_event_list_is_rendered(live_url):
    """Selenium UI smoke test; skipped where no Chrome is installed."""
    selenium = pytest.importorskip("selenium")
    from selenium import webdriver
    options = webdriver.ChromeOptions()
    for flag in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage"):
        options.add_argument(flag)
    try:
        driver = webdriver.Chrome(options=options)
    except Exception as exc:
        pytest.skip(f"Chrome/driver not available: {exc.__class__.__name__}")
    try:
        driver.get(live_url)
        driver.implicitly_wait(5)
        assert "Robotics Day" in driver.find_element("id", "events").text
    finally:
        driver.quit()
