# Campus Event Manager

A small Flask + SQLite application for managing campus events
(CSE 3206 Software Engineering Sessional, RUET).

## Modules
1. Users: sign-up and login (`app/users.py`)
2. Events: create, view, list (`app/events.py`)
3. Registration: capacity check, role-based price, observers (`app/registration.py`, `app/pricing.py`)
4. Notifications: in-app and email channels (`app/notifications.py`)
5. Reports: per-event and overall summaries (`app/reports.py`)

## Design patterns
Factory (NotifierFactory), Adapter (EmailAdapter), Strategy (pricing), Observer (registration).
UML: `docs/uml.png`.

## Run
    pip install -r requirements.txt
    python run.py
    # API documentation (Swagger UI): http://127.0.0.1:5000/docs
    # Web page: http://127.0.0.1:5000/  (demo logins: student@demo.com / staff@demo.com, password demo123)

## Test
    pytest --cov=app --cov-report=term-missing
The Selenium test is skipped automatically when Chrome is not installed.

## Workflow
Issues -> feature branch (`feature/<issue#>-name`) -> test first (red) -> code (green) -> pull request -> review -> merge.
See `docs/` for issues, pull request notes, learning log and reflection essay.

## Extending
Add a notification channel: write a `Notifier` subclass and register it in `NotifierFactory.create`.
Add a price rule: write a `PricingStrategy` subclass and map a role to it in `pricing.py`.

## AI assistance
An AI assistant (Claude) helped draft code, tests and documents. The author reviewed and can explain every part.
Tested with pytest and GitHub Actions CI.
