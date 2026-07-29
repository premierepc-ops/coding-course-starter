# Architecture — Shared class platform

One Flask app hosts **all students** on **one Railway project**. Students do not get their own Railway, tokens, or template-deploy path.

See **`CURRICULUM_FINAL.md`** (syllabus) and **`PLATFORM_PLAN.md`** (product decisions).

## Pieces

| Piece | Who owns it | Role |
|-------|-------------|------|
| **This repo** (`premierepc-ops/coding-course-starter`) | Instructor | Class platform: guides, quizzes, auth, About Me, guestbook, sandbox |
| **Lab Kit** (`lessons/` practice / thin student repo) | Student | Local Cursor + Python + git practice — **does not deploy** |
| **One Railway project** | Instructor | Live class URL + `/data` volume (`course.db`, `quiz.db`, etc.) |

**Existing standalone students (e.g. Jaqira) are left alone.** This model is for the template / next cohort.

## Auth

- Students: pick name → **per-student PIN** (hashed in `course.db`)
- Instructor: `/login?instructor=1` + `INSTRUCTOR_PASSWORD`
- Enroll / reset PIN: **`/admin/roster`** (instructor)

Bootstrap when DB empty: optional `LEARNER_SLUG` / `LEARNER_NAME` / `LEARNER_PIN` env vars, or `_LEARNERS_IN_REPO` in `course_config.py`. Prefer roster UI after first boot.

## Phase unlocks

**Pass the phase quiz (≥70%) to unlock the next phase.** Final exam unlocks when phases 0–6 are all passed ≥70%.

## Data (on Railway volume `DATA_DIR=/data`)

| File | Contents |
|------|----------|
| `course.db` | Users (PIN hashes), About Me bodies |
| `quiz.db` | Questions, attempts, notes |
| `guestbook.db` | Shared HTMX lab |
| `sandbox.db` | Per-slug notes wall |
| `session_feedback.db` | Debrief notes (students see only their own) |

## Student Day 1

1. Instructor enrolls learner + sets PIN  
2. Student gets **class URL + name + PIN**  
3. Sign in → Phase 0 → install Cursor/Python → hello.py in Lab Kit → About Me edit on class site → pass quizzes  

No `RAILWAY_TOKEN`. No collaborator invite for deploy. No “Use this template” as the live-site path.

## Deploy (instructor only)

Instructor pushes **this** repo to Railway (GitHub Source **or** Actions with a token on the **org** repo only). Students never hold deploy credentials. Phase 4 teaches the path as a watched demo.

## Key routes

| Route | Purpose |
|-------|---------|
| `/` | Course Home |
| `/tools` | Phase 0 glossary |
| `/start`, `/session/2`…`/6` | Phase guides |
| `/login` | Student / instructor sign-in |
| `/aboutme/<slug>` | Per-student About Me |
| `/guestbook/` | Shared HTMX reference |
| `/sandbox/<slug>/` | Per-student Phase 3+ sandbox |
| `/quiz/` | Quizzes + final |
| `/admin/roster` | Enroll / PIN |
| `/quiz/admin` | GPA + attempt review |
| `/healthz` | Health check |
