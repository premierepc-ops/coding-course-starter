"""Multi-student learner registry (SQLite on DATA_DIR).

Source of truth for enrollments and per-student PIN hashes.
Bootstrap: empty DB + LEARNER_SLUG/NAME (+ LEARNER_PIN) from env, or rows in course_config._LEARNERS_IN_REPO.
"""

from __future__ import annotations

import os
import re
import sqlite3
from datetime import datetime, timezone

from werkzeug.security import check_password_hash, generate_password_hash

from site_paths import db_path

DB_PATH = db_path("course.db")

_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,31}$")


def _connect() -> sqlite3.Connection:
    db = sqlite3.connect(DB_PATH, check_same_thread=False)
    db.row_factory = sqlite3.Row
    return db


def init_learner_store() -> None:
    db = _connect()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT NOT NULL UNIQUE,
            display_name TEXT NOT NULL,
            pin_hash TEXT NOT NULL,
            age INTEGER,
            is_active INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            last_login_at TEXT
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS about_me (
            user_id INTEGER PRIMARY KEY,
            body TEXT NOT NULL DEFAULT '',
            updated_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )
    db.commit()
    db.close()
    _bootstrap_from_config()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def validate_slug(slug: str) -> str | None:
    slug = (slug or "").strip().lower()
    if not _SLUG_RE.match(slug):
        return None
    return slug


def list_active_learners() -> list[dict]:
    """Shape: {id, slug, name, age?} for login dropdown and quiz personalization."""
    db = _connect()
    rows = db.execute(
        "SELECT id, slug, display_name, age FROM users WHERE is_active=1 ORDER BY display_name COLLATE NOCASE"
    ).fetchall()
    db.close()
    out = []
    for r in rows:
        entry = {"id": r["id"], "slug": r["slug"], "name": r["display_name"]}
        if r["age"] is not None:
            entry["age"] = r["age"]
        out.append(entry)
    return out


def list_all_learners() -> list[dict]:
    db = _connect()
    rows = db.execute(
        "SELECT id, slug, display_name, age, is_active, created_at, last_login_at FROM users ORDER BY display_name COLLATE NOCASE"
    ).fetchall()
    db.close()
    return [
        {
            "id": r["id"],
            "slug": r["slug"],
            "name": r["display_name"],
            "age": r["age"],
            "is_active": bool(r["is_active"]),
            "created_at": r["created_at"],
            "last_login_at": r["last_login_at"],
        }
        for r in rows
    ]


def get_by_slug(slug: str) -> dict | None:
    if not slug:
        return None
    db = _connect()
    row = db.execute(
        "SELECT id, slug, display_name, age, pin_hash, is_active FROM users WHERE slug=?",
        (slug.strip().lower(),),
    ).fetchone()
    db.close()
    if not row or not row["is_active"]:
        return None
    return {
        "id": row["id"],
        "slug": row["slug"],
        "name": row["display_name"],
        "age": row["age"],
        "pin_hash": row["pin_hash"],
    }


def get_by_id(user_id: int) -> dict | None:
    db = _connect()
    row = db.execute(
        "SELECT id, slug, display_name, age, is_active FROM users WHERE id=?",
        (user_id,),
    ).fetchone()
    db.close()
    if not row or not row["is_active"]:
        return None
    entry = {"id": row["id"], "slug": row["slug"], "name": row["display_name"]}
    if row["age"] is not None:
        entry["age"] = row["age"]
    return entry


def verify_pin(slug: str, pin: str) -> dict | None:
    learner = get_by_slug(slug)
    if not learner:
        return None
    if not pin or not check_password_hash(learner["pin_hash"], pin):
        return None
    db = _connect()
    db.execute("UPDATE users SET last_login_at=? WHERE id=?", (_now(), learner["id"]))
    db.commit()
    db.close()
    return {"id": learner["id"], "slug": learner["slug"], "name": learner["name"], "age": learner.get("age")}


def create_learner(slug: str, name: str, pin: str, age: int | None = None) -> tuple[dict | None, str | None]:
    """Returns (learner_dict, error_message)."""
    clean = validate_slug(slug)
    if not clean:
        return None, "Slug must be lowercase letters, numbers, hyphen/underscore (max 32)."
    name = (name or "").strip()
    if not name:
        return None, "Display name is required."
    pin = (pin or "").strip()
    if len(pin) < 4:
        return None, "PIN must be at least 4 characters."

    db = _connect()
    try:
        cur = db.execute(
            "INSERT INTO users (slug, display_name, pin_hash, age, is_active, created_at) VALUES (?,?,?,?,1,?)",
            (clean, name, generate_password_hash(pin), age, _now()),
        )
        db.commit()
        user_id = cur.lastrowid
    except sqlite3.IntegrityError:
        db.close()
        return None, f"Slug '{clean}' is already enrolled."
    db.close()
    return {"id": user_id, "slug": clean, "name": name, "age": age}, None


def reset_pin(slug: str, new_pin: str) -> str | None:
    new_pin = (new_pin or "").strip()
    if len(new_pin) < 4:
        return "PIN must be at least 4 characters."
    db = _connect()
    cur = db.execute(
        "UPDATE users SET pin_hash=? WHERE slug=?",
        (generate_password_hash(new_pin), slug.strip().lower()),
    )
    db.commit()
    db.close()
    if cur.rowcount == 0:
        return "Learner not found."
    return None


def set_active(slug: str, active: bool) -> str | None:
    db = _connect()
    cur = db.execute(
        "UPDATE users SET is_active=? WHERE slug=?",
        (1 if active else 0, slug.strip().lower()),
    )
    db.commit()
    db.close()
    if cur.rowcount == 0:
        return "Learner not found."
    return None


def get_about_me(user_id: int) -> str:
    db = _connect()
    row = db.execute("SELECT body FROM about_me WHERE user_id=?", (user_id,)).fetchone()
    db.close()
    return row["body"] if row else ""


def get_about_me_by_slug(slug: str) -> tuple[dict | None, str]:
    learner = get_by_slug(slug)
    if not learner:
        return None, ""
    return learner, get_about_me(learner["id"])


def save_about_me(user_id: int, body: str) -> None:
    body = (body or "").strip()
    db = _connect()
    db.execute(
        """
        INSERT INTO about_me (user_id, body, updated_at) VALUES (?,?,?)
        ON CONFLICT(user_id) DO UPDATE SET body=excluded.body, updated_at=excluded.updated_at
        """,
        (user_id, body, _now()),
    )
    db.commit()
    db.close()


def _bootstrap_from_config() -> None:
    """If DB empty, seed from course_config repo list or LEARNER_* env vars."""
    if list_all_learners():
        return

    from course_config import _LEARNERS_IN_REPO

    pin = os.environ.get("LEARNER_PIN", "").strip()
    seed: list[dict] = []

    if _LEARNERS_IN_REPO:
        for entry in _LEARNERS_IN_REPO:
            item = dict(entry)
            if not item.get("pin") and pin:
                item["pin"] = pin
            seed.append(item)
    else:
        slug = os.environ.get("LEARNER_SLUG", "").strip()
        name = os.environ.get("LEARNER_NAME", "").strip()
        if slug and name:
            entry = {"slug": slug, "name": name, "pin": pin}
            age = os.environ.get("LEARNER_AGE", "").strip()
            if age.isdigit():
                entry["age"] = int(age)
            seed.append(entry)

    for entry in seed:
        entry_pin = str(entry.get("pin") or pin or "").strip()
        if not entry_pin:
            # Local/dev without PIN: use a disposable default so enroll UI still works later.
            entry_pin = "0000"
        create_learner(
            entry["slug"],
            entry["name"],
            entry_pin,
            entry.get("age"),
        )
