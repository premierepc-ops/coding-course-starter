from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from learner_store import get_about_me, get_about_me_by_slug, get_by_slug, save_about_me

aboutme_bp = Blueprint("aboutme", __name__, template_folder="templates")


@aboutme_bp.route("/")
def index():
    """Own page when signed in; otherwise a short prompt to sign in / pick a slug."""
    if (
        current_user.is_authenticated
        and not getattr(current_user, "is_admin", False)
        and getattr(current_user, "slug", None)
    ):
        return redirect(url_for("aboutme.profile", slug=current_user.slug))
    return render_template("aboutme/index.html", name=None, body="", can_edit=False, slug=None)


@aboutme_bp.route("/<slug>")
def profile(slug):
    learner, body = get_about_me_by_slug(slug)
    if not learner:
        abort(404)
    can_edit = bool(
        current_user.is_authenticated
        and (
            getattr(current_user, "is_admin", False)
            or getattr(current_user, "slug", None) == learner["slug"]
        )
    )
    return render_template(
        "aboutme/index.html",
        name=learner["name"],
        body=body,
        can_edit=can_edit,
        slug=learner["slug"],
    )


@aboutme_bp.route("/<slug>/edit", methods=["GET", "POST"])
@login_required
def edit(slug):
    learner = get_by_slug(slug)
    if not learner:
        abort(404)
    if not (
        getattr(current_user, "is_admin", False)
        or getattr(current_user, "slug", None) == learner["slug"]
    ):
        abort(403)

    if request.method == "POST":
        body = request.form.get("body", "")
        save_about_me(learner["id"], body)
        flash("About Me saved — it's live on the class site.")
        return redirect(url_for("aboutme.profile", slug=learner["slug"]))

    return render_template(
        "aboutme/edit.html",
        name=learner["name"],
        slug=learner["slug"],
        body=get_about_me(learner["id"]),
    )
