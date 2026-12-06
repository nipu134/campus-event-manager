import re
import yaml
from app import create_app
from app.docs import SPEC_PATH


def spec():
    with open(SPEC_PATH) as f:
        return yaml.safe_load(f)


def test_spec_is_valid_openapi_3():
    s = spec()
    assert s["openapi"].startswith("3.")
    assert s["info"]["title"]


def test_every_api_route_is_documented():
    app = create_app(":memory:")
    documented = {(p, m.upper()) for p, ops in spec()["paths"].items() for m in ops}
    for rule in app.url_map.iter_rules():
        if rule.rule.startswith("/api"):
            path = re.sub(r"<(?:\w+:)?(\w+)>", r"{\1}", rule.rule)
            for method in rule.methods - {"HEAD", "OPTIONS"}:
                assert (path, method) in documented, f"{method} {path} missing in openapi.yaml"


def test_docs_endpoints_are_served():
    client = create_app(":memory:").test_client()
    assert client.get("/openapi.json").get_json()["openapi"].startswith("3.")
    page = client.get("/docs")
    assert page.status_code == 200 and b"swagger-ui" in page.data
