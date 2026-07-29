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

## 4. Teach

Follow **`CURRICULUM_FINAL.md`**. Phase unlock = quiz ≥70%.

## 5. Adding another student

Roster → Enroll. Same Railway. No new project, no new token.

## Existing standalone students

Leave them alone (e.g. Jaqira’s own repo + Railway). Do not migrate unless you explicitly choose to later.
