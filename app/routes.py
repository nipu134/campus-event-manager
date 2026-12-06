"""HTTP layer: thin JSON endpoints delegating to the services."""
from flask import Blueprint, current_app, jsonify, request

from app.registration import DuplicateRegistrationError

bp = Blueprint("api", __name__, url_prefix="/api")


def svc():
    return current_app.extensions["services"]


@bp.errorhandler(DuplicateRegistrationError)
def conflict(err):
    return jsonify(error=str(err)), 409


@bp.errorhandler(ValueError)
def bad_request(err):
    return jsonify(error=str(err)), 400


@bp.errorhandler(LookupError)
def not_found(err):
    return jsonify(error=str(err)), 404


@bp.post("/users")
def create_user():
    d = request.get_json(force=True)
    uid = svc().users.register(d.get("name", ""), d.get("email", ""),
                               d.get("password", ""), d.get("role", "student"))
    return jsonify(id=uid), 201


@bp.post("/login")
def login():
    d = request.get_json(force=True)
    user = svc().users.authenticate(d.get("email", ""), d.get("password", ""))
    if not user:
        return jsonify(error="invalid credentials"), 401
    return jsonify({k: v for k, v in user.items() if k != "password_hash"})


@bp.post("/events")
def create_event():
    d = request.get_json(force=True)
    eid = svc().events.create(d.get("title", ""), d.get("date"),
                              d.get("capacity", 0), d.get("fee", 0))
    return jsonify(id=eid), 201


@bp.get("/events")
def list_events():
    return jsonify(svc().events.list())


@bp.get("/events/<int:event_id>")
def get_event(event_id):
    return jsonify(svc().events.get(event_id))


@bp.post("/events/<int:event_id>/register")
def register(event_id):
    d = request.get_json(force=True)
    return jsonify(svc().registration.register(d.get("user_id"), event_id)), 201


@bp.get("/users/<int:user_id>/notifications")
def notifications(user_id):
    return jsonify(svc().notes.list_for_user(user_id))


@bp.get("/reports/events/<int:event_id>")
def event_report(event_id):
    return jsonify(svc().reports.event_summary(event_id))


@bp.get("/reports/summary")
def summary():
    return jsonify(svc().reports.overall_summary())
