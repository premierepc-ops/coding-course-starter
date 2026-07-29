"""Instructor roster: enroll learners, reset PINs, activate/deactivate."""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from learner_store import create_learner, list_all_learners, reset_pin, set_active

admin_roster_bp = Blueprint("admin_roster", __name__, template_folder="templates")


def _require_instructor():
    if not current_user.is_authenticated or not getattr(current_user, "is_admin", False):
        abort(403)


@admin_roster_bp.route("/admin/roster", methods=["GET", "POST"])
@login_required
def roster():
    _require_instructor()

    if request.method == "POST":
        action = request.form.get("action", "")
        if action == "enroll":
            age_raw = request.form.get("age", "").strip()
            age = int(age_raw) if age_raw.isdigit() else None
            learner, err = create_learner(
                request.form.get("slug", ""),
                request.form.get("name", ""),
                request.form.get("pin", ""),
                age,
            )
            if err:
                flash(err)
            else:
                flash(f"Enrolled {learner['name']} ({learner['slug']}). Give them their PIN in person.")
        elif action == "reset_pin":
            err = reset_pin(request.form.get("slug", ""), request.form.get("pin", ""))
            flash(err or "PIN updated.")
        elif action == "deactivate":
            err = set_active(request.form.get("slug", ""), False)
            flash(err or "Learner deactivated.")
        elif action == "activate":
            err = set_active(request.form.get("slug", ""), True)
            flash(err or "Learner activated.")
        return redirect(url_for("admin_roster.roster"))

    return render_template("admin_roster/roster.html", learners=list_all_learners())
