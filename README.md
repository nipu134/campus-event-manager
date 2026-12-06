# Campus Event Manager

A small Flask + SQLite application for managing campus events
(CSE 3206 Software Engineering Sessional, RUET).

## Features
- Users and login
- Events
- Event registration
- Notifications
- Reports

## Run
    pip install -r requirements.txt
    python run.py
    # API documentation (Swagger UI): http://127.0.0.1:5000/docs
    # Web page: http://127.0.0.1:5000/

## Test
    pytest --cov=app
