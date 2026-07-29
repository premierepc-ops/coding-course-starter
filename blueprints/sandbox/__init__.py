"""Per-learner sandbox for Phase 3+ features (isolated by slug)."""

import sqlite3

from flask import Blueprint, abort, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from learner_store import get_by_slug
from site_paths import db_path

sandbox_bp = Blueprint("sandbox", __name__, template_folder="templates")

DB_PATH = db_path("sandbox.db")


def _db():
    db = sqlite3.connect(DB_PATH, check_same_thread=False)
    db.row_factory = sqlite3.Row
    return db


def init_sandbox_db():
    db = _db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            slug TEXT NOT NULL,
            body TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_notes_slug ON notes(slug)")
    db.commit()
    db.close()


init_sandbox_db()


def _can_access(slug: str) -> bool:
    if not get_by_slug(slug):
        return False
    if not current_user.is_authenticated:
        return False
    if getattr(current_user, "is_admin", False):
        return True
    return getattr(current_user, "slug", None) == slug


@sandbox_bp.route("/")
@login_required
def index():
    if getattr(current_user, "is_admin", False):
        return render_template("sandbox/pick.html", message="Open /sandbox/<slug>/ for a learner.")
    if not getattr(current_user, "slug", None):
        abort(403)
    return redirect(url_for("sandbox.home", slug=current_user.slug))


@sandbox_bp.route("/<slug>/")
@login_required
def home(slug):
    if not _can_access(slug):
        abort(403)
    learner = get_by_slug(slug)
    db = _db()
    notes = db.execute(
        "SELECT id, body, created_at FROM notes WHERE slug=? ORDER BY id DESC LIMIT 50",
        (slug,),
    ).fetchall()
    db.close()
    return render_template("sandbox/home.html", learner=learner, notes=notes, slug=slug)


@sandbox_bp.route("/<slug>/notes", methods=["POST"])
@login_required
def post_note(slug):
    if not _can_access(slug):
        abort(403)
    body = (request.form.get("body") or "").strip()
    if body:
        # Store escaped by Jinja on render; reject absurd length
        body = body[:500]
        db = _db()
        db.execute("INSERT INTO notes (slug, body) VALUES (?, ?)", (slug, body))
        db.commit()
        db.close()
    if request.headers.get("HX-Request"):
        db = _db()
        notes = db.execute(
            "SELECT id, body, created_at FROM notes WHERE slug=? ORDER BY id DESC LIMIT 50",
            (slug,),
        ).fetchall()
        db.close()
        return render_template("sandbox/_notes.html", notes=notes)
    return redirect(url_for("sandbox.home", slug=slug))
