"""Application factory: wires repositories, services, patterns and routes."""
from types import SimpleNamespace

from flask import Flask

from app.db import connect, init_db
from app.events import EventRepository, EventService
from app.notifications import ConsoleMailClient, NotificationRepository, NotifierFactory
from app.registration import (AuditLogObserver, NotificationObserver,
                              RegistrationRepository, RegistrationService)
from app.reports import ReportService
from app.users import UserRepository, UserService


def create_app(db_path="campus.db", mail_client=None):
    app = Flask(__name__)
    conn = connect(db_path)
    init_db(conn)

    users, events = UserRepository(conn), EventRepository(conn)
    regs, notes = RegistrationRepository(conn), NotificationRepository(conn)
    factory = NotifierFactory(notes, mail_client or ConsoleMailClient())

    registration = RegistrationService(regs, users, events)
    registration.attach(NotificationObserver(factory.create("inapp")))
    registration.attach(NotificationObserver(factory.create("email")))
    registration.attach(AuditLogObserver())

    app.extensions["services"] = SimpleNamespace(
        users=UserService(users), events=EventService(events),
        registration=registration, reports=ReportService(regs, events),
        notes=notes, audit=registration._observers[-1],
    )

    from app.routes import bp
    app.register_blueprint(bp)
    from app.docs import docs_bp
    app.register_blueprint(docs_bp)
    from app.ui import ui_bp
    app.register_blueprint(ui_bp)
    return app
