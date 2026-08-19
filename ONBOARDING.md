# Onboarding a new learner (shared platform)

Everything for the **class site** lives in **this instructor-owned repo** → one Railway project. Students practice locally in a Lab Kit folder/repo that does **not** deploy.

## 0. Prerequisites

- Student has a laptop; will install Cursor + Python in Phase 1  
- Instructor Railway project ready (volume at `/data`, Variables set)  
- Read **`ARCHITECTURE.md`** and **`CURRICULUM_FINAL.md`**

Never commit `LEARNER_PIN` values, `INSTRUCTOR_PASSWORD`, or deploy tokens to git.

## 1. Deploy the class platform (once)

1. This repo → Railway (instructor owns the project).  
2. Variables: `SECRET_KEY`, `INSTRUCTOR_PASSWORD`, `DATA_DIR=/data`, `PORT=8080`.  
3. Volume mounted at `/data`.  
4. Confirm `/healthz` → `ok`.

Optional first-learner bootstrap via env: `LEARNER_SLUG`, `LEARNER_NAME`, `LEARNER_PIN` (only seeds when `course.db` is empty).

## 2. Enroll the student

1. Sign in as instructor: `/login?instructor=1`  
2. Open **Roster** → `/admin/roster`  
3. Enroll: display name, slug, **unique PIN**  
4. Give the student: **class URL + their name + their PIN** (text / in person — not git)

## 3. Lab Kit (local practice)

- Copy `lessons/_TEMPLATE/` → `lessons/<slug>/` on their machine, **or** give them a thin private Lab Kit repo with that folder.  
- No Railway. No `RAILWAY_TOKEN`. Git practice stays in the Lab Kit.

### Fedora / Linux laptop (Phase 1)

A stuck **Fedora system update** does not block class. Phase 1 only needs Cursor + Python 3 + Git.

| Symptom | What to do |
|---------|------------|
| GNOME Software / `dnf update` / `dnf upgrade` hangs, 404s, or “release no longer supported” | Skip the full update. Run `python3 --version` and `git --version`. If both print versions, continue. |
| Student was sent to python.org on Fedora | Stop. Distro Python is the right path. `python3 --version` first. |
| `python3` works, `python` does not | `sudo dnf install python-unversioned-command` so later `python hello.py` steps match the guides. |
| Python or Git actually missing | `sudo dnf install python3 python3-pip git python-unversioned-command` — those packages only, not a full upgrade. |
| `dnf` itself is broken (EOL Fedora) | `cat /etc/fedora-release`. If Python and Git already work, teach. OS upgrade is instructor work, not a student Day-1 task. |
| Cursor Linux download will not open | Use the **AppImage** from https://cursor.com. `chmod +x Cursor-*.AppImage`, then run it. If it still fails: `sudo dnf install fuse`. |
| Silverblue / Kinoite | Do not use `dnf`. Python is usually already there; Cursor is still the AppImage. |

## 4. Teach

Follow **`CURRICULUM_FINAL.md`**. Phase unlock = quiz ≥70%.

## 5. Adding another student

Roster → Enroll. Same Railway. No new project, no new token.

## Existing standalone students

Leave them alone (e.g. Jaqira’s own repo + Railway). Do not migrate unless you explicitly choose to later.
