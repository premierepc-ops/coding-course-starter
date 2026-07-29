# Coding Course — shared class platform

Flask teaching app for **PremierePC**: guides, quizzes, multi-student auth, About Me, guestbook lab, and per-student sandbox.

**Syllabus:** [`CURRICULUM_FINAL.md`](./CURRICULUM_FINAL.md)  
**Architecture:** [`ARCHITECTURE.md`](./ARCHITECTURE.md)  
**Onboarding:** [`ONBOARDING.md`](./ONBOARDING.md)

## Model

- **One Railway** hosts all students  
- **Per-student PIN** (enroll at `/admin/roster`)  
- **Quiz ≥70%** unlocks the next phase  
- Students practice in a local **Lab Kit** — they do not deploy  

## Local run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # set SECRET_KEY, INSTRUCTOR_PASSWORD
export FORCE_INSECURE_COOKIES=1
python3 app.py
```

Open http://localhost:5000 → instructor login → Roster → enroll a learner.

## Key URLs

| Path | Purpose |
|------|---------|
| `/tools` | Phase 0 |
| `/start` | Phase 1 |
| `/admin/roster` | Enroll / PIN reset |
| `/aboutme/<slug>` | Student About Me |
| `/sandbox/<slug>/` | Phase 3+ sandbox |
| `/quiz/` | Quizzes + final |

## Status

Template rebuild for the shared-platform model. Existing standalone student installs are left as-is.
