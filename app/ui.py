"""Minimal web page that lists events using the JSON API."""
from flask import Blueprint, render_template

ui_bp = Blueprint("ui", __name__)


@ui_bp.get("/")
def home():
    return render_template("index.html")
