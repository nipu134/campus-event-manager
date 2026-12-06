"""Users module: persistence and registration / login rules."""
from werkzeug.security import check_password_hash, generate_password_hash

ROLES = ("student", "staff", "guest")


class UserRepository:
    def __init__(self, conn):
        self.conn = conn

    def add(self, name, email, role, password_hash):
        cur = self.conn.execute(
            "INSERT INTO users (name, email, role, password_hash) VALUES (?, ?, ?, ?)",
            (name, email, role, password_hash),
        )
        self.conn.commit()
        return cur.lastrowid

    def get(self, user_id):
        row = self.conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return dict(row) if row else None

    def get_by_email(self, email):
        row = self.conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        return dict(row) if row else None


class UserService:
    def __init__(self, repo):
        self.repo = repo

    def register(self, name, email, password, role="student"):
        if not name or "@" not in email:
            raise ValueError("a name and a valid email are required")
        if len(password) < 6:
            raise ValueError("password must be at least 6 characters")
        if role not in ROLES:
            raise ValueError(f"role must be one of {ROLES}")
        if self.repo.get_by_email(email):
            raise ValueError("email already registered")
        return self.repo.add(name, email, role, generate_password_hash(password))

    def authenticate(self, email, password):
        user = self.repo.get_by_email(email)
        if user and check_password_hash(user["password_hash"], password):
            return user
        return None
