import json
import os
import hashlib

AUTH_FILE = "data/users.json"


def _hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def _load_users() -> dict:
    if not os.path.exists(AUTH_FILE):
        return {}
    with open(AUTH_FILE, "r") as f:
        return json.load(f)


def _save_users(users: dict):
    os.makedirs("data", exist_ok=True)
    with open(AUTH_FILE, "w") as f:
        json.dump(users, f, indent=2)


def register(username: str, password: str) -> bool:
    """Register a new user. Returns False if username already exists."""
    users = _load_users()
    if username in users:
        return False
    users[username] = _hash(password)
    _save_users(users)
    return True


def login(username: str, password: str) -> bool:
    """Validate credentials. Returns True if correct."""
    users = _load_users()
    return users.get(username) == _hash(password)