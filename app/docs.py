"""Serves the OpenAPI spec and a Swagger UI page (self-learned tool)."""
import os

import yaml
from flask import Blueprint, jsonify

SPEC_PATH = os.path.join(os.path.dirname(__file__), "openapi.yaml")
docs_bp = Blueprint("docs", __name__)

PAGE = """<!doctype html><html><head><title>API docs</title>
<link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css"></head>
<body><div id="swagger-ui"></div>
<script src="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
<script>SwaggerUIBundle({url: "/openapi.json", dom_id: "#swagger-ui"});</script>
</body></html>"""


@docs_bp.get("/openapi.json")
def openapi_json():
    with open(SPEC_PATH) as f:
        return jsonify(yaml.safe_load(f))


@docs_bp.get("/docs")
def docs():
    return PAGE
