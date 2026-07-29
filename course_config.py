"""Learner registry bridge + course constants.

Enrollments live in SQLite (learner_store). Optional seed sources when the DB is empty:
  - `_LEARNERS_IN_REPO` below, or
  - Railway/local env: LEARNER_SLUG, LEARNER_NAME, optional LEARNER_AGE + LEARNER_PIN
"""

from __future__ import annotations

import os

TEMPLATE_REPO = "https://github.com/premierepc-ops/coding-course-starter"

# Optional seed only when course.db has no users yet (see learner_store bootstrap).
_LEARNERS_IN_REPO: list[dict] = [
    # {"slug": "student", "name": "Student", "age": 19, "pin": "1234"},
]

LEARNER_TOKEN = "{{LEARNER}}"


def _env_fallback_learners() -> list[dict]:
    slug = os.environ.get("LEARNER_SLUG", "").strip()
    name = os.environ.get("LEARNER_NAME", "").strip()
    if not slug or not name:
        return []
    entry: dict = {"slug": slug, "name": name}
    age = os.environ.get("LEARNER_AGE", "").strip()
    if age.isdigit():
        entry["age"] = int(age)
    return [entry]


def get_learners() -> list[dict]:
    """Active learners for login / personalization. Prefer DB; fall back to seed lists."""
    try:
        from learner_store import list_active_learners

        rows = list_active_learners()
        if rows:
            return rows
    except Exception:
        pass

    if _LEARNERS_IN_REPO:
        return [
            {"slug": e["slug"], "name": e["name"], **({"age": e["age"]} if e.get("age") else {})}
            for e in _LEARNERS_IN_REPO
        ]
    return _env_fallback_learners()


class _LearnersView:
    """Always-fresh iterable so modules that import LEARNERS see new enrollments."""

    def _rows(self) -> list[dict]:
        return get_learners()

    def __iter__(self):
        return iter(self._rows())

    def __bool__(self):
        return bool(self._rows())

    def __len__(self):
        return len(self._rows())

    def __getitem__(self, index):
        return self._rows()[index]


LEARNERS = _LearnersView()
