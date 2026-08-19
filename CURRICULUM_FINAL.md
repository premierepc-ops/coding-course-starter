# FINAL Curriculum Plan — Never Coded → Coding with Cursor

**Status:** FINAL plan for rebuild. Supersedes the phase content in `TRAINING_PROGRAM.md`, `start_guide.py`, `session_guides.py`, `tools_guide.py`, and Phase quiz banks where they conflict.  
**Platform companion:** `PLATFORM_PLAN.md` (shared Railway, auth, data model).  
**End state:** A student who has never coded can open Cursor, write and run Python, use AI without depending on it, ship a small web feature they can explain, and keep learning on their own.

---

## 0. Product shape (non-negotiable)

| Piece | What it is |
|-------|------------|
| **Class Platform** | One Flask app on **one** Railway. Guides, quizzes, auth, progress, About Me, guestbook lab, sandboxes. Instructor-owned git → deploy. |
| **Lab Kit** | Thin private repo per student: `lessons/<slug>/` scripts only. Git practice. **No deploy. No RAILWAY_TOKEN.** |
| **Day-1 credential** | Class URL + name + **per-student PIN** |
| **Advance** | **Pass phase quiz (≥70%) to unlock the next phase** |
| **Existing students** | **Leave standalone as-is** (e.g. Jaqira). Rebuild is **template-only**. |
| **Progress notes** | Instructor notes / milestones in admin later — not `progress.md` as the unlock gate |
| **Student UI** | Never shows instructor ops, tokens, deploy pitfalls, or Railway runbooks |

### What “coding with Cursor” means at graduation

The student can, without the instructor driving every keystroke:

1. Open Cursor, open a project folder, use the terminal  
2. Write and run Python they understand (or fully explain if AI-assisted)  
3. Predict before run; read errors before asking AI  
4. Use Tab / Ask / Composer on purpose, within Hobby budget  
5. Use git: add, commit, push, branch, open a PR  
6. Add a small Flask feature by copying patterns in *this* codebase  
7. Explain the path from their edit → live class site (conceptually)  
8. Keep secrets out of git; not trust raw user input in the browser  

---

## 1. Hard rules (keep — enforce every phase)

| # | Rule | When it starts |
|---|------|----------------|
| 1 | **Explain rule** — no commit / no “keep AI code” until every line explained | Phase 1 |
| 2 | **Branch rule** — Lab Kit practice → `main` OK; platform app code → branch + instructor merge | Phase 1 (git words); enforced Phase 3+ |
| 3 | **Git-only deploy** — no editing the live server by hand | Phase 4 (concept) |
| 4 | **Logs rule** — student reads the error first | Phase 1 |
| 5 | **Escalation** — DNS, secrets rotation, billing, destructive ops → instructor | All phases |
| 6 | **This codebase** — match existing patterns, don’t invent new stacks | Phase 3 |
| 7 | **Cursor Hobby budget** — type for drills; batch Composer; check usage dashboard | Phase 1 |

### Pedagogy (every session)

- Student types early; agent coaches  
- Predict before run (wrong guess OK; no-guess not OK)  
- Paste-without-thinking → stop and line-quiz  
- Celebrate real wins (first live page, first feature), not trivia  
- Correct plainly; slow down when frustrated  

### Assessment layers (every phase)

| Layer | What | Gate |
|-------|------|------|
| **Explain** | Narrate every line before keep/commit | Continuous |
| **Quiz** | Scenario MC at `/quiz/phase/N`, ≥70% to advance | End of phase |
| **Doing** | Build (no AI) + Debug (broken artifact) + Catch-AI (from Phase 2) | End of phase; instructor signs |

**Graduation =** final quiz ≥70% **AND** capstone done **AND** all doing checks cleared **AND** explain every line of capstone. All four.

### Pacing tracks

| Track | Session length | Notes |
|-------|----------------|-------|
| Younger (~11–14) | ~45–60 min | Split long phases; more scaffolding |
| Adult beginner (~15+) | 90–120 min | Full phase in a sitting OK; push “why” |

Rough total: **~20–30 instructor hours** over ~6 weeks at 4–6 hrs/week. Phases, not calendar, define progress.

---

## 2. Skill spine (parity map)

Every concept has an **introduce → practice → assess** home. Nothing on a quiz that was never taught. Nothing taught that never gets used again (except Phase 0 vocabulary).

| Skill | Introduce | Practice | Assess |
|-------|-----------|----------|--------|
| What code / Python / Cursor / terminal are | 0.1 | 1.1–1.3 | Quiz 0, Quiz 1 |
| Predict-then-run | 0.2 | 1.3+ | Doing all phases |
| Sign-in / class site | 1.2 | ongoing | — |
| `print`, run script, read SyntaxError | 1.3 | 2.0 | Quiz 1, Doing 1 |
| Cursor usage / Ask vs Composer | 1.4 | 2.7, 6 | Quiz 1, Doing |
| Explain rule on AI output | 1.4 | 2.7+ | Graduation |
| Git: add / commit / push (words + one commit) | 1.6 | 2.5 | Quiz 1–2 |
| About Me live on class site | 1.5 | — | Milestone |
| Lists, loops, `if`, `=` vs `==` | 2.1–2.2 | 2.9 | Quiz 2 |
| Functions + `return` | 2.3 | 2.9 | Quiz 2, Doing 2 |
| Dicts + `.items()` | 2.4 | 2.9 | Quiz 2 |
| Branches, merge, conflict | 2.5–2.6 | 3.9 | Quiz 2–3 |
| JSON read | 2.8 | — | Quiz 2 |
| Catch-AI bugs | 2.7 | 3–5 | Doing |
| Local Flask run (Lab Kit mini-app or platform clone) | 3.1 | 3.8 | Milestone |
| Blueprints, routes, URL predict | 3.2 | 3.8, 6 | Quiz 3, Doing 3 |
| Jinja `extends`, `{{ }}` / `{% %}` | 3.3 | 3.8 | Quiz 3 |
| `request.form` vs `request.args` | 3.4 | Doing 3 | Quiz 3 |
| SQLite `get_db()`, parameterized SQL | 3.5 | 3.8, 5.6 | Quiz 3, 5 |
| HTMX partial pattern | 3.6 | 3.8, 6 | Quiz 3 |
| PRG (non-HTMX concept) | 3.7 | Quiz only | Quiz 3 |
| Deploy path (class site) | 4.0–4.2 | 4.4 | Quiz 4 |
| Secrets / volume mental model | 4.3 | 5.3 | Quiz 4–5 |
| Debug: branch / Actions / cache / logs | 4.4 | 6 | Quiz 4, Doing 4 |
| HTTPS limits | 5.1 | — | Quiz 5 |
| XSS + autoescape | 5.4 | Doing 5 | Quiz 5 |
| Shared-site threat model | 5.1–5.2, 5.7 | — | THREATS.md + Quiz 5 |
| Capstone plan → build → demo | 6.1–6.5 | — | Demo + rebuild check |
| Final synthesis | — | — | Final ≥70% |

---

## 3. Phase 0 — Meet your tools  
**Goal:** Know what the tools *are* before installing anything.  
**Time:** ~45–50 min · **Where:** Class platform only · **Installs:** none

### Lessons

| ID | Time | Lesson | Student does | Acceptance |
|----|------|--------|--------------|------------|
| **0.1** | 10m | What is this course? | Welcome on `/`: class site = quizzes/progress; laptop = where you type code | Answers: “Where do I type?” → Cursor; “Where are quizzes?” → browser |
| **0.2** | 20m | Meet your tools | Read `/tools` with instructor — **Day-1 glossary (10 terms only)** | Points at each tool and says one plain sentence |
| **0.3** | 5m | Predict before you run | Instructor demos `print("hi")`; student guesses output first | Makes a guess (wrong OK) |
| **0.4** | 10m | Phase 0 quiz | `/quiz/phase/0` | ≥70% or oral retest on misses |
| **0.5** | 5m | Debrief | What clicked / still foggy | Submitted or discussed |

### Day-1 glossary (exactly these 10)

1. Code · 2. Python · 3. Cursor · 4. Terminal · 5. This website (class site) · 6. AI assistant · 7. Git (save-history) · 8. Commit · 9. Push · 10. Sign-in / PIN  

**Deferred to later phases:** GitHub, Clone, Use this template, Fork, Branch, PR, Railway (introduced when used).

### Phase 0 quiz (rewrite bank — 10 Q)

| # | Concept |
|---|---------|
| 1 | Git = local save-history (not the website, not deploy) |
| 2 | Commit = snapshot + message |
| 3 | Push = send commits to GitHub (when we use GitHub) |
| 4 | Terminal = text window for commands |
| 5 | Python = language that runs your scripts |
| 6 | Cursor = editor + AI; you own what ships |
| 7 | Class site = quizzes and progress in the browser |
| 8 | AI = explore/sketch; you must understand what you keep |
| 9 | Sign-in = your name + your PIN (yours alone) |
| 10 | Predict before run = best guess before you hit enter |

**Remove:** Fork definition as Day-1 required; Railway “rebuilds on push” detail (move to Phase 4).

### Agent-only (not student Phase 0)

Pre-session **instructor/agent recon** of the platform codebase stays in agent docs — **never labeled Phase 0 on Course Home**. Student Phase 0 = glossary only.

### Unlock → Phase 1

Instructor marks Phase 0 complete after quiz (or oral) + debrief.

---

## 4. Phase 1 — Tools, first code, first live page  
**Goal:** Cursor + Python working; first script; responsible AI once; personal page on class site; git words.  
**Time:** ~2–2.5 hr (split for younger track) · **Where:** Local Lab Kit + class platform  
**KILL from student path:** Use this template, collaborator invite, RAILWAY_TOKEN, GitHub Actions, Railway Source, deploy pitfalls panel

### Lessons

| ID | Time | Where | Lesson | Student does | Acceptance |
|----|------|-------|--------|--------------|------------|
| **1.1** | 25m | Local | Install & verify | Install Cursor + Python 3; `python --version` or `python3 --version`; `git --version`; open Cursor usage dashboard. Fedora: skip python.org and skip a stuck `dnf update` — distro Python + Cursor AppImage. | Version strings print; found dashboard |
| **1.2** | 10m | Platform | Sign in | Open class URL → pick name → enter **their** PIN → Course Home shows their name | Signed in; sees Phase 1 guide |
| **1.3** | 30m | Lab Kit | First code, no AI | Create `lessons/<slug>/hello.py`; two `print`s; predict-run; break syntax on purpose; read error; fix | Runs; explains both lines; reads one traceback aloud |
| **1.4** | 20m | Lab Kit | AI responsibly | One scoped Ask/Composer task (e.g. favorite-color script); comment every line; explain before save; check usage | Explains every line; knows type vs Tab vs Agent cost |
| **1.5** | 20m | Platform | About Me on class site | Signed-in form → save → view `/aboutme/<slug>` live (DB, no PR wait) | Their content visible after refresh |
| **1.6** | 15m | Lab Kit | Git words + one commit | Instructor demos commit; student commits `hello.py` via Source Control; oral: add / commit / push | Describes all three in own words |
| **1.7** | 15m | Platform | Phase 1 quiz | `/quiz/phase/1` | ≥70% |
| **1.8** | 10m | Live | Doing checks | **Build:** 3-line script from blank file, no AI · **Debug:** broken `print` / SyntaxError | Both cleared |
| **1.9** | 5m | Platform | Debrief + unlock | Phase debrief; instructor unlocks Phase 2 | Phase 2 open |

### Phase 1 quiz (rewrite — only taught topics)

| # | Concept |
|---|---------|
| 1 | Wrong folder → “can't open file” |
| 2 | `git add` stages |
| 3 | Commit local ≠ push |
| 4 | Unclosed string → SyntaxError |
| 5 | Predict-then-run habit |
| 6 | AI code must be explained before keep |
| 7 | Cursor Hobby: batch one Composer prompt |
| 8 | Class site vs laptop (where each work happens) |
| 9 | Their PIN is personal (don’t share) |
| 10 | Logs rule: read the error first |

**Move out of Phase 1 quiz:** Flask blueprints, `render_template`, `register_blueprint`, `SECRET_KEY` / `.env` (→ Phase 3 / 5).

### Milestones (admin checklist)

- [ ] Cursor + Python + git verified; usage dashboard seen  
- [ ] Signed in on class site  
- [ ] `hello.py` typed (no AI), run, one error fixed  
- [ ] One AI-assisted script fully explained  
- [ ] About Me live on class site  
- [ ] Oral add / commit / push  
- [ ] Quiz ≥70%  
- [ ] Doing checks cleared  

### Done when

Hello runs locally + About Me on class site + quiz ≥70% + doing checks + can explain what they wrote.

---

## 5. Phase 2 — Python & git fluency  
**Goal:** Core Python muscle memory; branches; AI audit habit.  
**Time:** ~2.5–3 hr · **Where:** Lab Kit only (no deploy)

### Lessons

| ID | Time | Lesson | Student does | Acceptance |
|----|------|--------|--------------|------------|
| **2.0** | 10m | Warm-up | Predict-then-run on `hello.py` | 2+ predictions or explains misses |
| **2.1** | 20m | Lists & loops | `family.py`: list of names + `for` | Explains what `name` is each pass |
| **2.2** | 15m | `if` + `=` vs `==` | Filter names; **explicit** assignment vs comparison | States difference out loud; uses `==` correctly |
| **2.3** | 20m | Functions & `return` | `greet(name)`; **debug** missing `return` → `None` | Fixes None bug; explains why |
| **2.4** | 15m | Dicts | Name→age dict; `.items()` loop | Lookup + filtered loop works |
| **2.5** | 25m | Branches | `git checkout -b practice-…`; edit; commit; switch; merge | Describes why branches exist |
| **2.6** | 15m | Merge conflict (scripted) | Instructor creates conflict; student resolves markers | Resolves, commits, explains conflict |
| **2.7** | 15m | AI audit | AI writes `mystery.py`; line comments; **catch-AI** off-by-one planted | Catches bug before run |
| **2.8** | 20m | JSON | Ship `people.json` + teach `json.load`; `read_people.py` | Formatted print; explains `import json` |
| **2.9** | 15m | Build (no AI) | `filter_by_age(people, min_age)` from blank | Works + verbal explain |
| **2.10** | 20m | Quiz + review | `/quiz/phase/2`; drill weak topics | ≥70% |

### Lab Kit must ship with Phase 2

```
lessons/_TEMPLATE/
  hello.py          # from Phase 1 pattern
  people.json       # sample data for 2.8
  .gitkeep
```

Student copies to `lessons/<slug>/`.

### Phase 2 quiz (align 1:1)

| # | Concept | Lesson |
|---|---------|--------|
| 1 | Loop output | 2.1 |
| 2 | Dict key lookup | 2.4 |
| 3 | `=` vs `==` | 2.2 |
| 4 | Missing return → None | 2.3 |
| 5 | Function returns string | 2.3 |
| 6 | Merge conflict meaning | 2.6 |
| 7 | List index | 2.1 |
| 8 | `.items()` + filter | 2.2/2.4 |
| 9 | Branch merge concept | 2.5 |
| 10 | `json` + `open` behavior | 2.8 |

### Doing checks

- **Build:** filter function, no AI (2.9)  
- **Debug:** missing `return` (2.3)  
- **Catch-AI:** off-by-one / wrong index (2.7)  

### Done when

All lessons + quiz ≥70% + doing checks. Instructor unlocks Phase 3.

---

## 6. Phase 3 — Extend the class app  
**Goal:** Read a real request path; add a small interactive feature using this codebase’s patterns.  
**Time:** ~3.5–4 hr (two sessions for younger) · **Where:** Class platform sandbox **or** Lab Kit mini-Flask until sandbox ships  
**Deploy:** Not required. Feature works in sandbox/local. Instructor merge → class deploy is Phase 4 payoff.

### Architecture for “extend without their own Railway”

```
Class platform (one Railway)
├── /guestbook/           ← HTMX reference (shared)
├── /aboutme/<slug>/      ← their Phase 1 page
└── /sandbox/<slug>/…     ← their Phase 3 (+ later capstone) routes
         tables / rows scoped by user_id
```

**MVP until sandbox exists:** Lab Kit `lab_app.py` with one guestbook-clone blueprint on `localhost`.

### Lessons

| ID | Time | Lesson | Student does | Acceptance |
|----|------|--------|--------------|------------|
| **3.0** | 15m | Platform tour | Use live `/guestbook/`; instructor narrates request | Student retells: browser → route → DB → HTML |
| **3.1** | 20m | Recon Part B | Trace real `guestbook` files; fill short recon notes | Paper/diagram of hx-post → POST → partial |
| **3.2** | 25m | Routes & URLs | Add GET route on sandbox/lab; predict URL | Page loads; URL predicted correctly |
| **3.3** | 20m | Jinja | `extends`, blocks, `{{ }}` vs `{% %}` | Points to each in their template |
| **3.4** | 25m | Forms & POST | Form → `request.form.get`; **debug** `request.args` bug | Fixes None; explains difference |
| **3.5** | 25m | SQLite pattern | Copy `get_db()`, `CREATE TABLE`, `INSERT (?, ?)` | Insert + list works; `print` debug habit |
| **3.6** | 30m | HTMX partials | hx-post / hx-target / `_partial.html` | Submit updates list without full reload |
| **3.7** | 10m | PRG concept | Teach Post/Redirect/Get for **non-HTMX** forms; contrast HTMX | Explains when redirect is used |
| **3.8** | 45m | Feature | Notes wall / poll / shout box; empty + weird input | End-to-end; explains every line |
| **3.9** | 15m | PR | Open PR to **org platform repo** (or instructor pair-merge for younger) | PR open / merged per track |
| **3.10** | 20m | Quiz | `/quiz/phase/3` | ≥70% |

### Phase 3 quiz (rewrite — kill `food_bp` / family-site leftovers)

| # | Concept | Lesson |
|---|---------|--------|
| 1 | Blueprint prefix + route → URL (`aboutme` or `sandbox`, not `food`) | 3.2 |
| 2 | `{% extends "base.html" %}` | 3.3 |
| 3 | `request.form` vs `request.args` | 3.4 |
| 4 | Debug with `print` / read error | 3.5 |
| 5 | PRG for non-HTMX forms | 3.7 |
| 6 | Jinja `{% for %}…{% else %}` | 3.6 |
| 7 | Match this codebase (`sqlite3`, not invent SQLAlchemy) | 3.5 |
| 8 | HTMX hx-post / hx-target | 3.6 |
| 9 | Add a gallery/list route under existing prefix | 3.2 |
| 10 | `{{ }}` vs `{% %}` | 3.3 |

### Doing checks

- **Build:** DB list route from scratch (no AI)  
- **Debug:** POST handler reading `request.args`  
- **Catch-AI:** subtly wrong `url_for` or missing `register_blueprint`  

### Done when

Feature works in sandbox/local + quiz ≥70% + doing checks + PR opened (or pair-merged). **Not** “my Railway is green.”

---

## 7. Phase 4 — How the class site goes live  
**Goal:** Mental model of deploy + diagnose from logs — **never operate Railway.**  
**Time:** ~60–75 min · **Where:** Instructor screen-share + class site + short written notes in Lab Kit

### Lessons

| ID | Time | Lesson | Student does | Acceptance |
|----|------|--------|--------------|------------|
| **4.0** | 5m | Four boxes | Draw: Cursor → GitHub (org) → Actions → Railway (class) | Can redraw from memory |
| **4.1** | 15m | Watch green deploy | Instructor shares Actions + Railway Deployments | Names what “green” means in both |
| **4.2** | 10m | Trace a merge | Find merge on GitHub; predict live change; hit `/healthz` | “Merge to main triggers deploy” |
| **4.3** | 10m | Secrets & volume | Instructor shows Variables + `/data`; student explains why | One sentence each: secrets not in git; SQLite needs volume |
| **4.4** | 15m | Debug theater | Three scenarios: wrong branch, browser cache, failed Action — student calls cause first | Uses checklist: branch → Actions → deploy → hard refresh → runtime log |
| **4.5** | 10m | Write it down | `lessons/<slug>/DEPLOY_NOTES.md` — path in **their** words (no token steps) | Instructor can follow their notes |
| **4.6** | 10m | Quiz | `/quiz/phase/4` | ≥70% |

### Phase 4 quiz (rewrite — instructor-demo framing)

All questions use “the class site / instructor shows you,” **never** “your Railway project/dashboard.”

| # | Concept |
|---|---------|
| 1 | Wrong branch merged → old content |
| 2 | Deploy replaces running code (Gunicorn reload concept) |
| 3 | Hand-edit on server gets overwritten by next git deploy |
| 4 | `DATA_DIR=/data` + volume = scores survive redeploy |
| 5 | Don’t commit `.db` that overwrites production |
| 6 | `/healthz` means process is up |
| 7 | Hard refresh / cache |
| 8 | Runtime logs show tracebacks while serving |
| 9 | App listens on `PORT` the host provides |
| 10 | Checklist order when “change isn’t live” |

**Remove from bank / final synthesis:** `systemctl`, SSH `.env` on VPS, rsync, sudoers — legacy, not this course.

### Doing check

Diagnose one staged “not live” scenario from screenshots/logs (branch vs failed Action vs cache).

### Done when

Can explain path + pass quiz + written notes + debug check. Phase 3 feature visible on class URL after instructor merge (payoff).

---

## 8. Phase 5 — Security on a shared class site  
**Goal:** Think like someone protecting a multi-user app.  
**Time:** ~2–2.5 hr · **Where:** Class site + Lab Kit / sandbox for drills

### Lessons

| ID | Time | Lesson | Student does | Acceptance |
|----|------|--------|--------------|------------|
| **5.1** | 15m | Map assets | List: guestbook, quiz scores, About Me, notes — what matters | Written asset list |
| **5.2** | 15m | Trust boundaries | Anonymous vs student vs instructor — who sees what | Correctly places 3 example actions |
| **5.3** | 15m | HTTPS | Lock icon; what it protects / doesn’t | Plain-English explanation |
| **5.4** | 20m | XSS lab | Submit `<script>` on guestbook; see autoescape; instructor shows `\| safe` danger | Explains why script didn’t run |
| **5.5** | 15m | Secrets | `.gitignore`, `git log -p` demo, rotate if leaked; **per-student PIN** vs shared PIN | Never commits secrets; knows ask instructor to reset PIN |
| **5.6** | 25m | Catch-AI security | Planted f-string SQL; planted `\| safe` on user HTML | Catches both before “ship” |
| **5.7** | 30m | THREATS.md | Fill **template** (below); PR or submit in admin | Defends each section verbally |
| **5.8** | 15m | Quiz | `/quiz/phase/5` | ≥70% |

### THREATS.md template (ship in Lab Kit or platform form)

```markdown
# Threat model — class site
## Assets (what we’re protecting)
## Actors (bots, curious classmate, anonymous visitor)
## Attack scenarios (at least 3)
## Controls that already exist
## Gaps (honest — what we don’t have yet)
```

### Phase 5 quiz (align + add shared-site items)

Keep strong items: HTTPS limits, git history secret, XSS/autoescape, SQL injection, SECRET_KEY leak, `.env` add mistake, realistic attacker, bad upload.  
**Add/replace:** classmate guessing someone else’s PIN; reading another student’s scores (should be impossible); stored XSS via guestbook.  
**Defer deep CSRF / HttpOnly** to short teaching beat if kept on final — don’t test untaught.

### Doing checks

- Catch-AI SQL injection  
- Catch-AI `| safe`  
- Defend THREATS.md sections  

### Done when

THREATS.md approved + quiz ≥70% + catch-AI checks.

---

## 9. Phase 6 — Capstone + final  
**Goal:** Plan, build, ship, and explain a feature that is *theirs*.  
**Time:** ~1–2 weeks wall time · **Where:** `/sandbox/<slug>/` on class platform (preferred) or Lab Kit local track if sandbox not ready

### Definition of done (explicit)

| # | Criterion | Evidence |
|---|-----------|----------|
| 1 | CAPSTONE.md approved | ≤1 page: user, feature, success metric, files touched; instructor checkbox |
| 2 | Working feature | Route + DB + template (± HTMX) using guestbook patterns |
| 3 | Edge cases | Empty, long, `<script>` — shown live |
| 4 | Branch + PR merged (or sandbox enabled) | Git history / class URL |
| 5 | Feature README | How to use + how to test |
| 6 | Explain every line | Demo night; unexplained lines removed |
| 7 | Phase 6 quiz ≥70% | Dashboard |
| 8 | Final exam ≥70% | Dashboard |
| 9 | Rebuild check | Instructor picks one function; student rebuilds in ~10 min blank file |

### Session beats

| Day | Beat |
|-----|------|
| D1 | Scope workshop → CAPSTONE.md → sign-off |
| D2–4 | Build: DB → route → template → HTMX; daily commits; batched AI |
| D5 | Edge cases + README + PR |
| D6 | Phase 6 quiz + Final exam |
| D7 | Demo night + graduation checklist |

### Phase 6 quiz (keep concept hygiene)

Empty input validation; local vs prod mismatch; build order DB→route→template; good commits; explain-rule; IndexError; PRG duplicate submit; edge-case testing; read errors; Actions/log diagnosis framed as **class deploy**.

### Final exam

| Pool | Count | Rules |
|------|-------|-------|
| Phases 1–6 banks | 60 | Only questions aligned to rewritten banks |
| Synthesis | 40 | **Rewrite:** class-site scenarios only; kill VPS/systemctl/rsync/sudoers; include Cursor habits, multi-user leaks, HTMX+SQLite, git PR flow |
| Phase 0 | — | Optional warm-up; **not** required in final (keep dashboard GPA 0–6) |
| Unlock | — | Change to: all phase quizzes **passed ≥70%** (not merely attempted) |
| Pass | ≥70% | Enforced for graduation checklist |

---

## 10. Course Home / nav (student experience from page 1)

| Surface | Shows |
|---------|-------|
| `/` first visit | Welcome: class site + laptop; CTA → Phase 0 |
| `/tools` | Phase 0 glossary (10 terms) |
| `/start` | Phase 1 **student** lessons only — no instructor blocks, no pitfalls |
| `/session/2`…`/6` | Phase guides matching this doc |
| `/aboutme/<slug>` | Their page |
| `/guestbook/` | Reference lab |
| `/sandbox/<slug>/` | Their features (when built) |
| `/quiz` | Phases + final |
| `/admin` (instructor) | Enroll, PIN reset, unlock phase, milestones, GPA, notes |

**Locked phases:** gray until instructor unlocks previous phase complete in DB.

---

## 11. Instructor admin (replaces progress.md editing)

Per learner:

1. Enroll / deactivate / reset PIN / cohort  
2. Phase status: locked / active / complete  
3. Milestone checkboxes (from each phase section above)  
4. What’s next note  
5. Quiz GPA + wrong-topic drill-down (existing)  
6. Session notes  
7. Unlock next phase  

**Never again:** “edit a file on GitHub so she can click Phase 2.”

---

## 12. Migration notes (curriculum-facing)

| Old | New |
|-----|-----|
| Use this template = Day 1 | Lab Kit clone or unzip; platform is already live |
| RAILWAY_TOKEN in Phase 1 | Deleted from student curriculum |
| About Me HTML in student repo + Actions wait | About Me form on platform |
| Phase 1 quiz Flask/SECRET_KEY | Moved to Phase 3/5 |
| `food_bp` quiz fiction | `sandbox` / `aboutme` |
| Phase 4 “your Railway dashboard” | “class site / instructor shows” |
| Final unlock on attempt | Unlock on phase pass ≥70% |
| progress.md unlock | Admin DB unlock |
| Two “Phase 0”s (glossary vs recon) | Student glossary only; recon = agent prework |

---

## 13. Build order (implementation after approval)

### Wave 0 — Stop the bleeding (1 PR)
1. Gate `deploy_pitfalls`, `roles_note`, `step.instructor` behind `{% if is_instructor %}`  
2. Rewrite Phase 0 glossary to 10 terms  
3. Rewrite Phase 1 student steps in `start_guide.py` to §4 (no tokens)  

### Wave 1 — Platform MVP
4. Users + per-PIN auth + admin enroll  
5. Progress DB + unlock UI + milestone checkboxes  
6. About Me DB + `/aboutme/<slug>`  
7. Single Railway cutover; migrate Jaqira  

### Wave 2 — Curriculum parity
8. Lab Kit repo with Phase 1–2 scaffolding  
9. Rewrite quizzes Phase 0–6 + synthesis (this doc)  
10. Rewrite `session_guides.py` Phases 2–6  
11. THREATS.md template; CAPSTONE.md template  
12. Final unlock = all phases passed ≥70%  

### Wave 3 — Sandbox & polish
13. `/sandbox/<slug>/` blueprint isolation  
14. Phase 3/6 PR path into org repo  
15. Docs: ARCHITECTURE, ONBOARDING, DEPLOY (instructor-only), TRAINING_PROGRAM agent brief  

---

## 14. Approval checklist (Matthew)

Confirm each line:

- [x] **C0** End state = “coding with Cursor” checklist in §0 — **APPROVED**  
- [x] **C1** Phase 0–6 lesson tables are the syllabus of record — **APPROVED**  
- [x] **C2** Kill student Railway/token/template-deploy path — **APPROVED**  
- [x] **C3** Quiz banks will be rewritten for parity (no untaught questions) — **APPROVED**  
- [x] **C4** Quiz ≥70% required to **advance phases** + final unlock on passes — **APPROVED**  
- [x] **C5** Graduation = final + capstone + doing checks + explain — **APPROVED**  
- [x] **C6** Wave 0 (hide instructor ops + Phase 0/1 rewrite) ships first — **APPROVED**  
- [x] **C7** Leave Jaqira / standalone students as-is — **template-only rebuild** — **APPROVED**  

---

## 15. One-page journey (student view)

```
Phase 0  Read tools → short quiz
    ↓
Phase 1  Install Cursor/Python → hello.py → one AI pass → About Me live → git words → quiz
    ↓
Phase 2  Lists/loops/functions/dicts → branches/conflict → AI audit → JSON → quiz
    ↓
Phase 3  Trace guestbook → add sandbox feature (HTMX+SQLite) → PR → quiz
    ↓
Phase 4  Watch class site deploy → debug theater → quiz
    ↓
Phase 5  Shared-site threats → XSS → secrets → THREATS.md → quiz
    ↓
Phase 6  Capstone → final → demo night → graduate
```

**That is the course.** Everything else is implementation detail in `PLATFORM_PLAN.md` and Wave 0–3 above.
