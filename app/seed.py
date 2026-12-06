"""Demo data so the application is not empty on first run."""


def seed_demo_data(app):
    svc = app.extensions["services"]
    if svc.events.list():
        return False
    svc.users.register("Demo Student", "student@demo.com", "demo123", "student")
    svc.users.register("Demo Staff", "staff@demo.com", "demo123", "staff")
    svc.events.create("Robotics Day", "2026-12-20", 50, 100)
    svc.events.create("Quiz Night", "2026-12-22", 30, 0)
    svc.events.create("Tech Fest", "2027-01-05", 200, 250)
    return True
