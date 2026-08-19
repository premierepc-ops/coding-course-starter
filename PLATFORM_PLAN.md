# Platform Plan — Shared Multi-Student Class

**Status:** Planning — do not implement until Matthew approves.  
**Syllabus of record:** [`CURRICULUM_FINAL.md`](./CURRICULUM_FINAL.md) — full phase-by-phase lessons, quizzes, pacing, and graduation. This file is the **platform/infra** companion only.  
**Why this exists:** The per-student template clone + per-student Railway + `RAILWAY_TOKEN` rollout failed with a real learner (Jaqira). Instructor ops warnings (`deploy_pitfalls`, Step 1b Railway runbook) are visible on student `/start`. Progress unlocks live in git files that were never created.

---

## 1. Verdict (pinned decisions)

| Decision | Choice |
|----------|--------|
| Hosting | **ONE** Railway project hosts **all** students |
| Source of truth for the live class site | Instructor org repo only (`premierepc-ops/...`) |
| Student Day-1 credential | Class URL + name + **per-student PIN** |
| Phase unlock | **Quiz pass ≥70%** unlocks the next phase (not `progress.md`) |
| Scores | Shared `quiz.db` (or single schema) scoped by `user_id` |
| Student GitHub | Thin **Lab Kit** for local Cursor/Python/git practice — **does not deploy** |
| Railway tokens / Actions / collaborator invites | **Removed from student path entirely** |
| Student-facing UI | **Never** shows instructor ops, token steps, or deploy pitfalls |
| Phase unlock authority | **Quiz pass ≥70% advances** to the next phase (instructor override later in admin) |
| Existing students (Jaqira) | **Leave standalone as-is.** Rebuild applies to **this template only** — no cutover/migration of her Railway or repo. |

**One sentence:** Host the classroom once; teach coding and Cursor locally; put Railway back in the syllabus only as a watched demo.

---

## 2. What broke (evidence)

1. **Wrong product shape** — LMS + quiz + student sandbox + deploy artifact were one repo copied per student.
2. **Day-1 ops tax** — Use this template → invite collaborator → Railway token → GitHub secret → empty Source. None of that teaches coding.
3. **Instructor content leaked to students** — `templates/session.html` renders `deploy_pitfalls` and every `step.instructor` block with no `{% if is_instructor %}` guard. `/start` is public.
4. **Progress never wired** — `.learners/` only had `_TEMPLATE` in Jaqira’s repo; unlocks read missing `progress.md` → phase stuck.
5. **This agent cannot open her private repo** — collaborator access is on Matthew’s GitHub login, not the template-bound cloud agent. That is a symptom of the two-repo model, not a tooling quirk.
6. **Auth not multi-tenant** — one shared `LEARNER_PIN` for every name on the dropdown; env path registers only one learner.

---

## 3. Product vision

### Roles

| Who | Does |
|-----|------|
| Instructor | Enroll students, set/reset PINs, unlock phases, review quizzes/notes, teach live |
| Student | Learn what coding is, use Cursor + AI well, write Python locally, take quizzes, see own progress |
| Not a Day-1 user | Railway dashboard, GitHub Actions secrets, collaborator invites |

### Day-1 journey (replacement for Phase 1 Steps 1 + 1b)

1. Instructor (before class): Admin → Add learner → set PIN → phase 0 open.
2. Give student: **live URL + name + PIN**.
3. Sign in → Course Home → `/tools` glossary → optional Phase 0 quiz.
4. Install Cursor + Python; verify `python --version` (or `python3 --version` on Fedora/Linux). A stuck Fedora `dnf update` is not a blocker.
5. Clone/open **Lab Kit** → type `hello.py` by hand → run in terminal.
6. Edit **About Me on the class site** (in-app form → DB). Live immediately. No PR, no Actions wait.
7. Done when: hello runs locally + About Me saved + Phase 1 quiz ≥70% + can explain add/commit/push.

### Success metric

A beginner finishes “hello + About Me” in one sitting **without debugging GitHub↔Railway**.

---

## 4. Architecture

```
premierepc-ops/coding-course  (instructor git)
        │
        ▼
ONE Railway service + /data volume
        │
        ├─ /login          per-student PIN (hashed)
        ├─ /               progress from DB
        ├─ /quiz           attempts scoped by user_id
        ├─ /aboutme/<slug> per-user content in DB
        ├─ /guestbook      shared HTMX lab
        └─ /admin          enroll, unlock, notes, GPA

Student laptop: Cursor + Python + Lab Kit repo (git practice only)
```

### Split

| Platform (shared Railway) | Lab Kit (per student, local) |
|---------------------------|------------------------------|
| Guides, Course Home, auth | `lessons/<name>/hello.py` etc. |
| Quizzes, GPA, progress DB | Phase 2 drills, git branch practice |
| About Me (DB), guestbook | Capstone code drafts (until sandbox exists) |
| Instructor admin | No deploy workflow |

---

## 5. Data model (MVP)

SQLite on Railway volume (`DATA_DIR=/data`). WAL mode.

| Table | Purpose |
|-------|---------|
| `cohorts` | Class groups; login list filters to active cohort |
| `users` | `id`, `slug`, `display_name`, `role`, `cohort_id`, `pin_hash`, `age`, `is_active` |
| `progress` | Per `(user_id, phase)`: status, whats_next, milestones_json |
| `session_notes` | Instructor/agent narrative (replaces progress.md prose) |
| `learner_profiles` | Goals, experience, private instructor notes |
| `about_me` | Per-user published page content |
| `quiz_*` | Existing tables; `user_id` becomes real FK (stop hash-of-slug) |
| `guestbook_messages` | Add optional `author_user_id` |
| `session_step_feedback` | Keep; always filter by learner for student views |

### Isolation rules (hard)

- Every learner query: `WHERE user_id = ?` from session.
- PIN: hash only; instructor can reset, never view.
- Age / private notes: owner + instructor only.
- Sign-in dropdown: **active cohort** only.
- Session feedback “recent” snippets: **no cross-learner leak** to students.
- About Me: public by design; warn before publish.

---

## 6. Auth

| Current | Target |
|---------|--------|
| One `LEARNER_PIN` for all names | Per-user `pin_hash` |
| `LEARNERS` in `course_config.py` or single env tuple | `users` table; admin enroll |
| `user_id = hash(slug)` | Stable DB `users.id` |
| Instructor password env-only | Keep env for MVP; optional DB later |

No SSO in MVP. Rate limit stays (5 attempts / 15 min).

---

## 7. Curriculum changes

| Phase | Change |
|-------|--------|
| 0 | Keep glossary. Railway is “your class website,” not something students configure. |
| 1 | **Rewrite.** Kill template/collaborator/token/Actions steps. Keep Cursor, Python, hello, git vocabulary, About Me on class site. |
| 2 | Keep — all local Lab Kit. |
| 3 | Teach routes/HTMX/SQLite via shared guestbook pattern + per-user sandbox tables **or** local mini-app. Done ≠ Railway green. |
| 4 | **Retimed.** Instructor screen-shares deploy of **the class site** once. Students never create tokens. Rewrite quiz items that assume student-owned Railway. |
| 5 | Keep; emphasize multi-user threats (other students, public guestbook). |
| 6 | Capstone on shared sandbox routes (preferred) or solid local demo. Personal Railway is non-goal. |

### Immediate content fix (can ship before full MVP)

In `templates/session.html`: wrap `deploy_pitfalls`, `roles_note`, and `step.instructor` in `{% if is_instructor %}`. Rewrite `start_guide.py` student steps even if DB work is still in progress.

---

## 8. Admin UI (extend `/quiz/admin`)

New class-management surface (can live under `/admin` or expand quiz admin):

1. Roster: add / deactivate learner, set/reset PIN, cohort
2. Progress: unlock phase, edit what’s next, tick milestones
3. Existing: GPA tiles, wrong answers, session notes, session-feedback link

No more editing `progress.md` on GitHub to unstick a student.

---

## 9. Existing students (leave alone)

**Jaqira and any other standalone student installs stay as-is.** No migration, no cutover, no touching her Railway or `jungwon79/jaqira-coding-course`.

This rebuild lands in **`premierepc-ops/coding-course-starter` (template)** for the next cohort only. Optional later: disable student `railway-deploy.yml` in the template so new clones cannot recreate the old failure mode.

---

## 10. Implementation phases

### MVP — before next real teaching session

1. Tenant DB + per-student PIN auth + stable user ids  
2. Progress in DB + instructor unlock UI  
3. Student UI purge (no ops/token/pitfalls on `/start`) + Phase 1 rewrite  
4. About Me edit → DB → public `/aboutme/<slug>`  
5. Single Railway deploy from instructor repo  
6. Docs rewrite: `ARCHITECTURE.md`, `ONBOARDING.md`, `DEPLOY.md` (instructor-only), `TRAINING_PROGRAM.md` Phase 1/4  
7. Template cutover for **new** students only — existing standalone learners untouched  

**MVP exit criteria:** Two **new** learners on one URL; isolated scores; quiz ≥70% advances phases; Phase 1 guide has zero token/collaborator steps; Jaqira’s standalone site left alone.

### v1

- Cohort filter / archive  
- Phase 3 sandbox blueprint `/sandbox/<slug>/...`  
- Lab Kit repo (`coding-lab-starter`)  
- Admin GPA grid + CSV export  
- Markdown export of notes for Cursor handoff  
- Fix cross-learner feedback leakage  

### v2

- Capstone PR into org platform repo (CI on instructor repo only)  
- Optional personal static publish lesson (Pages — not Railway-per-student)  
- Postgres only if SQLite becomes a real bottleneck  

---

## 11. Docs / files that encode the broken model (rewrite list)

**Full rewrite:** `DEPLOY.md`, `ARCHITECTURE.md`, `ONBOARDING.md`, `README.md`  

**Partial:** `TRAINING_PROGRAM.md`, `.learners/_TEMPLATE/*`, `start_guide.py`, `tools_guide.py`, `session_guides.py`, `course_config.py`, `.github/workflows/railway-deploy.yml`, `.env.example`, quiz Phase 4 questions that assume student-owned Railway  

---

## 12. Non-goals

- One Railway project per student  
- Student-held `RAILWAY_TOKEN`  
- Google/GitHub SSO in MVP  
- Making beginners production SREs in Phase 1  
- Auto-advancing phases from quiz score alone  
- Full LMS (Canvas/Moodle)  
- Browser IDE replacing Cursor  
- Instructor ops warnings on student pages “just in case”  
- Keeping “Use this template → collaborator → Actions → Railway” as Plan A  

---

## 13. Approval checklist (Matthew)

Reply yes/no (or edit) on each before coding starts:

- [ ] **A.** One shared Railway for all students — approved  
- [ ] **B.** Per-student PIN in DB — approved  
- [ ] **C.** Progress unlocks in DB + admin UI (kill progress.md as runtime) — approved  
- [ ] **D.** About Me moves to in-app DB edit on class site — approved  
- [ ] **E.** Thin Lab Kit repo for local practice (no deploy) — approved  
- [ ] **F.** Ship student-UI purge (`session.html` gating + Phase 1 rewrite) **first** as a fast PR while MVP builds — approved  
- [x] **G.** **Do NOT migrate Jaqira** — leave her standalone; template-only rebuild — **APPROVED**  
- [ ] **H.** Platform repo name stays `coding-course-starter` **or** rename to `coding-course` (pick one)  
- [x] **I.** Quiz ≥70% required to advance phases — **APPROVED**  

---

## 14. Suggested build order after approval

1. Wave 0: hide instructor content on `/start`; rewrite Phase 0/1; **quiz ≥70% advances phases**  
2. Schema + auth + admin enroll/PIN  
3. Progress notes in DB (optional); gates already quiz-driven  
4. About Me DB  
5. Docs + Lab Kit stub  
6. New-student cutover on shared Railway (standalone learners untouched)  
7. Delete student deploy path from template
