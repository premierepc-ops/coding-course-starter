import os
import re

from dotenv import load_dotenv
from flask import Flask, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user
from markupsafe import Markup, escape
from werkzeug.middleware.proxy_fix import ProxyFix

load_dotenv()

app = Flask(__name__)

if not os.environ.get("SECRET_KEY"):
    raise RuntimeError(
        "Missing SECRET_KEY. Set it in Railway Variables or a local .env file "
        "(copy from .env.example)."
    )

app.secret_key = os.environ["SECRET_KEY"]


def _use_secure_cookies() -> bool:
    """Secure cookies on Railway/HTTPS; allow HTTP localhost unless forced."""
    if os.environ.get("FORCE_INSECURE_COOKIES") == "1":
        return False
    if os.environ.get("RAILWAY_ENVIRONMENT") or os.environ.get("RAILWAY_PROJECT_ID"):
        return True
    return os.environ.get("SESSION_COOKIE_SECURE", "").lower() in ("1", "true", "yes")


app.config["SESSION_COOKIE_SECURE"] = _use_secure_cookies()
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

from blueprints.course_auth import course_auth_bp, init_auth
from blueprints.aboutme import aboutme_bp
from blueprints.guestbook import guestbook_bp
from blueprints.quiz import quiz_bp
from blueprints.session_feedback import session_feedback_bp
from blueprints.admin_roster import admin_roster_bp
from blueprints.sandbox import sandbox_bp
from course_dashboard import build_dashboard, build_nav, current_phase_for_user
from learner_store import init_learner_store
from session_feedback_store import feedback_counts, recent_for_step
from session_guides import SESSION_GUIDES, session_unlocked, session_url, sessions_for_nav
from start_guide import START_GUIDE
from tool_icons import TOOL_ICONS
from tools_guide import TOOLS_GUIDE
from course_config import LEARNERS

init_learner_store()
init_auth(app)

app.register_blueprint(course_auth_bp, url_prefix="/")
app.register_blueprint(aboutme_bp, url_prefix="/aboutme")
app.register_blueprint(guestbook_bp, url_prefix="/guestbook")
app.register_blueprint(quiz_bp, url_prefix="/quiz")
app.register_blueprint(session_feedback_bp)
app.register_blueprint(admin_roster_bp)
app.register_blueprint(sandbox_bp, url_prefix="/sandbox")


def _feedback_bundle(session_num: int, is_instructor: bool, signed_in: bool) -> dict:
    counts = feedback_counts(session_num)
    can_submit = is_instructor or signed_in
    # Students only see their own debrief notes; instructors see the class.
    slug = None
    if signed_in and not is_instructor:
        slug = getattr(current_user, "slug", None)
    step_recent: dict[int, list] = {
        0: recent_for_step(session_num, 0, limit=2, learner_slug=slug),
    }
    guide = SESSION_GUIDES.get(session_num) or {}
    for step in guide.get("steps", []):
        step_recent[step["num"]] = recent_for_step(
            session_num, step["num"], limit=2, learner_slug=slug
        )
    return {
        "session_num": session_num,
        "feedback_counts": counts,
        "step_recent": step_recent,
        "can_submit_feedback": can_submit,
        "feedback_learners": list(LEARNERS) if is_instructor else None,
    }


@app.route("/healthz")
def healthz():
    return "ok", 200


@app.route("/")
def home():
    ctx = build_dashboard(current_user, request.host)
    return render_template("index.html", **ctx)


@app.route("/start")
def start_here():
    return _render_session(1)


@app.route("/session/<int:session_num>")
def session_guide(session_num):
    if session_num not in SESSION_GUIDES:
        abort(404)
    if session_num == 1:
        return redirect(url_for("start_here"))
    return _render_session(session_num)


def _render_session(session_num: int):
    is_instructor = bool(
        current_user
        and getattr(current_user, "is_authenticated", False)
        and getattr(current_user, "is_admin", False)
    )
    signed_in = bool(
        current_user
        and getattr(current_user, "is_authenticated", False)
        and not is_instructor
    )
    unlocked = 0
    if signed_in:
        unlocked = current_phase_for_user(current_user)
    elif is_instructor:
        unlocked = 6

    if not session_unlocked(session_num, unlocked, is_instructor, signed_in or session_num == 1):
        flash(
            f"Phase {session_num} is locked. Your instructor opens each phase by updating progress.md — "
            f"check Course Home for your current phase."
        )
        return redirect(url_for("home"))

    all_sessions = sessions_for_nav(unlocked, is_instructor, signed_in or session_num == 1)
    next_session = next((s for s in all_sessions if s["num"] == session_num + 1), None)
    guide = SESSION_GUIDES[session_num]
    return_to = session_url(session_num)
    ctx = {
        "guide": guide,
        "learners": LEARNERS if session_num == 1 else None,
        "all_sessions": all_sessions,
        "next_session": next_session,
        "return_to": return_to,
        "is_instructor": is_instructor,
        **_feedback_bundle(session_num, is_instructor, signed_in),
    }
    return render_template("session.html", **ctx)


@app.route("/tools")
def tools_glossary():
    is_instructor = bool(
        current_user
        and getattr(current_user, "is_authenticated", False)
        and getattr(current_user, "is_admin", False)
    )
    signed_in = bool(
        current_user
        and getattr(current_user, "is_authenticated", False)
        and not is_instructor
    )
    return render_template(
        "tools.html",
        guide=TOOLS_GUIDE,
        icons=TOOL_ICONS,
        return_to="/tools",
        is_instructor=is_instructor,
        **_feedback_bundle(0, is_instructor, signed_in),
    )


@app.context_processor
def inject_nav():
    unlocked = 0
    if current_user and getattr(current_user, "is_authenticated", False):
        if getattr(current_user, "is_admin", False):
            unlocked = 6
        else:
            unlocked = current_phase_for_user(current_user)
    return {
        "nav": build_nav(current_user),
        "nav_active": request.endpoint,
        "unlocked_phase": unlocked,
        "learners_registered": LEARNERS,
    }


@app.template_filter("linkify")
def linkify_filter(text):
    """Turn URLs and site paths in step directions into clickable links."""
    if not text:
        return Markup("")
    s = str(escape(text))
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(
        r'(https?://[^\s<>"\']+)',
        r'<a href="\1" target="_blank" rel="noopener">\1</a>',
        s,
    )
    s = re.sub(
        r'(?<![\w/.])(/(?:tools|start|login|aboutme|guestbook|quiz(?:/[\w/.-]*)?|healthz|session/\d+)(?:/[\w/.-]*)?)(?![\w/])',
        r'<a href="\1">\1</a>',
        s,
    )
    return Markup(s)


@app.template_global()
def display_of(username):
    from blueprints.quiz import get_learner

    learner = get_learner(username)
    return learner["name"] if learner else username


if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "").lower() in ("1", "true", "yes")
    app.run(debug=debug)
