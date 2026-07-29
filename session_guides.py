"""Student-facing phase guides — Phase 1 at /start, Phases 2–6 at /session/<n>."""

from start_guide import START_GUIDE

SESSION_2_GUIDE = {
    "session_num": 2,
    "phase_num": 2,
    "title": "Phase 2 — Python & git fluency",
    "time_estimate": "About 2.5–3 hours (split for younger track)",
    "intro": (
        "Phase 1 got Cursor, Python, and your first page working. Now you build muscle memory "
        "in your Lab Kit — lists, loops, functions, dicts, branches, and reading AI code before "
        "you trust it. No deploy this phase. Everything stays in lessons/ on your laptop."
    ),
    "milestones": [
        "Lists, loops, if, = vs ==, functions + return, dicts",
        "Branch, merge, and resolve one merge conflict",
        "AI audit with catch-AI off-by-one before you run",
        "Read JSON and print formatted output",
        "Build filter_by_age with no AI; quiz ≥70%",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Warm-up — predict before you run",
            "summary": "Reopen hello.py and practice the habit.",
            "directions": [
                "Open lessons/<your-slug>/hello.py from Phase 1 (or copy from lessons/_TEMPLATE/).",
                "Before you run it, say out loud what you think each line will print.",
                "Run it. Right or wrong — update your mental model from the output.",
                "Make at least two predictions this session. “I don’t know” is not a prediction — guess first.",
            ],
        },
        {
            "num": 2,
            "title": "Lists & loops — family.py",
            "summary": "A list of names and a for loop.",
            "directions": [
                "In lessons/<your-slug>/, create family.py.",
                "Make a list of names (real or silly). Print each name with a for loop.",
                "After it runs, explain out loud what the loop variable is on each pass.",
            ],
        },
        {
            "num": 3,
            "title": "if + = vs ==",
            "summary": "Filter names; assignment is not comparison.",
            "directions": [
                "Add an if that filters names (e.g. only print names longer than 4 letters).",
                "Say the difference out loud: = assigns a value; == asks “are these equal?”",
                "Use == correctly in your filter. Predict, then run.",
            ],
        },
        {
            "num": 4,
            "title": "Functions & return",
            "summary": "greet(name) that returns a string — and a None bug.",
            "directions": [
                "Write a function greet(name) that returns a greeting string (not only print).",
                "Call it and print the result. Predict what you see.",
                "Debug drill: temporarily remove return so the function returns None. Run it. Fix it.",
                "Explain why missing return gave None.",
            ],
        },
        {
            "num": 5,
            "title": "Dicts & .items()",
            "summary": "Name → age lookup and a filtered loop.",
            "directions": [
                "Turn your data into a dict: name → age (or favorite color).",
                "Look up one value by key. Loop with .items() and print both sides.",
                "Add a filter (e.g. only ages above a number). Predict, then run.",
            ],
        },
        {
            "num": 6,
            "title": "Branches",
            "summary": "Try something without breaking main.",
            "directions": [
                "In your Lab Kit repo, commit any open work on main.",
                "Create a branch: git checkout -b practice-… (pick a short name).",
                "Edit a file, commit with a message in your own words.",
                "Switch back to main — notice the edit is gone. Switch to your branch again.",
                "Merge your practice branch into main with your instructor. Describe why branches exist.",
            ],
        },
        {
            "num": 7,
            "title": "Merge conflict (scripted)",
            "summary": "Resolve the markers; explain what happened.",
            "directions": [
                "Your instructor sets up a small conflict on purpose.",
                "Open the conflicted file. Find the conflict markers (<<<<<<<, =======, >>>>>>>).",
                "Keep the right lines, remove the markers, commit the fix.",
                "Explain in one sentence what a merge conflict means.",
            ],
        },
        {
            "num": 8,
            "title": "AI audit — catch the bug before you run",
            "summary": "AI writes mystery.py; you comment every line and catch a planted bug.",
            "directions": [
                "Ask Cursor to write a short mystery.py that uses a loop and an if.",
                "Before running: add a comment above every line in your own words.",
                "Catch-AI: your instructor (or the prompt) plants an off-by-one / wrong index. Find it before you run.",
                "Only then run. Read those comments out loud — explain every line before you keep the file.",
            ],
        },
        {
            "num": 9,
            "title": "JSON — people.json + read_people.py",
            "summary": "Load a file and print formatted people.",
            "directions": [
                "Copy lessons/_TEMPLATE/people.json into lessons/<your-slug>/ (or create the same shape).",
                "Write read_people.py that uses import json, opens the file, and json.load.",
                "Print each person in a readable format (name and age).",
                "Explain what import json and open do before you commit.",
            ],
        },
        {
            "num": 10,
            "title": "Build check — filter_by_age (no AI)",
            "summary": "From a blank file, no AI helper.",
            "directions": [
                "From a blank file, write filter_by_age(people, min_age) with no AI.",
                "It should return people at or above min_age. Use your people data.",
                "Run it. Explain every line out loud to your instructor.",
            ],
        },
        {
            "num": 11,
            "title": "Phase 2 quiz — ≥70% advances you",
            "summary": "Scenario quiz. Pass to unlock Phase 3.",
            "directions": [
                "Sign in on the class site if you’re not already.",
                "Take the Phase 2 quiz at /quiz/phase/2.",
                "Score ≥70% to advance to Phase 3. Below 70%? Review wrong answers with your instructor, then retake.",
                "Doing checks for this phase: Build (filter_by_age, no AI), Debug (missing return → None), Catch-AI (off-by-one).",
            ],
            "link": {"label": "Open Phase 2 quiz", "href": "/quiz/phase/2"},
        },
    ],
}

SESSION_3_GUIDE = {
    "session_num": 3,
    "phase_num": 3,
    "title": "Phase 3 — Extend the class app",
    "time_estimate": "About 3.5–4 hours (two sessions for younger track)",
    "intro": (
        "You read a real request path on the shared class site, then add a small interactive "
        "feature using this codebase’s patterns — blueprints, Jinja, SQLite, HTMX. "
        "Work in /sandbox/<your-slug>/ on the class platform, or a Lab Kit mini-Flask app on "
        "localhost until sandbox is ready. You do not deploy. No personal Railway."
    ),
    "milestones": [
        "Retell guestbook path: browser → route → DB → HTML",
        "GET route + Jinja template on sandbox or local lab app",
        "Form POST with request.form; SQLite insert + list",
        "HTMX partial updates without full reload",
        "Feature works locally/sandbox; PR opened (or pair-merged); quiz ≥70%",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Platform tour — live guestbook",
            "summary": "Use /guestbook/ while your instructor narrates the request.",
            "directions": [
                "On the class site, open /guestbook/. Submit a test message.",
                "Listen while your instructor narrates: browser → route → database → HTML back.",
                "Retell that path in your own words before you move on.",
            ],
            "link": {"label": "Open guestbook", "href": "/guestbook/"},
        },
        {
            "num": 2,
            "title": "Recon — trace guestbook files",
            "summary": "Paper or diagram: hx-post → POST → partial.",
            "directions": [
                "In Cursor, open the guestbook blueprint and its templates.",
                "Trace: hx-post on the form → POST route → database write → _partial.html response.",
                "Fill short recon notes or a diagram. Ask about anything that still feels like magic.",
            ],
        },
        {
            "num": 3,
            "title": "Routes & URLs",
            "summary": "Add a GET route; predict the URL before you visit it.",
            "directions": [
                "Work under /sandbox/<your-slug>/ on the class platform, or in a Lab Kit lab_app.py clone of the guestbook pattern.",
                "Add a GET route that returns a page. Predict the full URL before you open the browser.",
                "Load the page. Confirm your prediction. (Patterns use aboutme or sandbox prefixes — not made-up blueprints.)",
            ],
        },
        {
            "num": 4,
            "title": "Jinja — extends, blocks, {{ }} vs {% %}",
            "summary": "Point to each piece in your template.",
            "directions": [
                "Make your page extend base.html with blocks.",
                "Use {{ }} for values and {% %} for logic (if/for).",
                "Point to extends, a block, {{ }}, and {% %} in your template and say what each does.",
            ],
        },
        {
            "num": 5,
            "title": "Forms & POST — request.form vs request.args",
            "summary": "Form data lives in request.form; debug the None bug.",
            "directions": [
                "Add a form that POSTs. Read fields with request.form.get(…).",
                "Debug drill: temporarily read request.args instead — see None / empty. Fix it.",
                "Explain the difference: form body vs query string in the URL.",
            ],
        },
        {
            "num": 6,
            "title": "SQLite pattern — get_db(), CREATE, INSERT",
            "summary": "Copy this codebase’s sqlite3 style — don’t invent a new stack.",
            "directions": [
                "Copy the get_db() pattern used by guestbook.",
                "CREATE TABLE if needed. INSERT with placeholders (?, ?), not string glue.",
                "Insert a row and list rows on the page. Use print() to debug when stuck.",
            ],
        },
        {
            "num": 7,
            "title": "HTMX partials",
            "summary": "hx-post / hx-target / _partial.html — update without full reload.",
            "directions": [
                "Copy guestbook’s HTMX pattern: hx-post, hx-target, and a partial template.",
                "Submit the form. The list should update without a full page reload.",
                "Point to hx-post and hx-target and explain what each does.",
            ],
        },
        {
            "num": 8,
            "title": "PRG concept (non-HTMX)",
            "summary": "Post/Redirect/Get when you’re not using HTMX.",
            "directions": [
                "Learn Post/Redirect/Get: after a normal form POST, redirect so refresh doesn’t double-submit.",
                "Contrast with HTMX: partial swap often replaces the redirect pattern.",
                "Explain when you’d use a redirect vs an HTMX partial.",
            ],
        },
        {
            "num": 9,
            "title": "Build your feature",
            "summary": "Notes wall, poll, or shout box — end-to-end in sandbox or local.",
            "directions": [
                "Pick notes wall, poll, or shout box. Build it with route + DB + template (± HTMX).",
                "Try empty input and weird characters. Fix what breaks.",
                "Explain every line of your feature out loud before you call it done.",
                "Done means it works in sandbox or on localhost — not “deployed on my own server.”",
            ],
        },
        {
            "num": 10,
            "title": "Open a PR (or pair-merge)",
            "summary": "Branch + PR to the org platform repo, or instructor pair-merge.",
            "directions": [
                "Commit on a feature branch. Push the branch.",
                "Open a pull request to the org class platform repo (or pair-merge with your instructor on the younger track).",
                "Your instructor reviews. Merge comes when they say so — live class deploy payoff is Phase 4.",
            ],
        },
        {
            "num": 11,
            "title": "Phase 3 quiz — ≥70% advances you",
            "summary": "Pass to unlock Phase 4. Feature working locally/sandbox is enough.",
            "directions": [
                "Take the Phase 3 quiz when your feature works in sandbox or local.",
                "Score ≥70% to advance to Phase 4. Review misses with your instructor if needed, then retake.",
                "Doing checks: Build (DB list route, no AI), Debug (POST reading request.args), Catch-AI (wrong url_for or missing register_blueprint).",
            ],
            "link": {"label": "Open Phase 3 quiz", "href": "/quiz/phase/3"},
        },
    ],
}

SESSION_4_GUIDE = {
    "session_num": 4,
    "phase_num": 4,
    "title": "Phase 4 — How the class site goes live",
    "time_estimate": "About 60–75 minutes",
    "intro": (
        "You learn the mental model of how the shared class site deploys — Cursor → GitHub → "
        "Actions → Railway — by watching your instructor’s screen. You never operate Railway. "
        "You write the path in your own words and practice diagnosing “not live” from logs."
    ),
    "milestones": [
        "Draw the four boxes: Cursor → GitHub → Actions → Railway (class)",
        "Name what “green” means in Actions and Deployments",
        "Explain secrets not in git + SQLite volume in one sentence each",
        "DEPLOY_NOTES.md in your Lab Kit; debug checklist used once",
        "Quiz ≥70%",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Four boxes",
            "summary": "Draw the path from edit to live class site.",
            "directions": [
                "Draw four boxes: Cursor → GitHub (org) → Actions → Railway (class site).",
                "Redraw from memory for your instructor. This is the only deploy path in this course.",
            ],
        },
        {
            "num": 2,
            "title": "Watch a green deploy",
            "summary": "Instructor shares Actions + Railway Deployments — you watch.",
            "directions": [
                "Your instructor shares their screen. You do not log into Railway.",
                "Watch GitHub Actions and the class site Deployments until both show green.",
                "Name what “green” means in each place.",
            ],
        },
        {
            "num": 3,
            "title": "Trace a merge",
            "summary": "Merge to main triggers the class deploy.",
            "directions": [
                "Together, find a merge on GitHub for the class platform repo.",
                "Predict what will change on the live class URL.",
                "Hit /healthz on the class site — process up should look healthy.",
                "Say out loud: “Merge to main triggers deploy.”",
            ],
            "link": {"label": "Class site health check", "href": "/healthz"},
        },
        {
            "num": 4,
            "title": "Secrets & volume",
            "summary": "Why secrets stay out of git; why SQLite needs a volume.",
            "directions": [
                "Your instructor shows where Variables and /data live for the class site — you watch only.",
                "Explain in one sentence: secrets are not committed to git.",
                "Explain in one sentence: SQLite needs a volume so scores survive redeploy.",
            ],
        },
        {
            "num": 5,
            "title": "Debug theater",
            "summary": "Call the cause before you peek at the answer.",
            "directions": [
                "Three scenarios: wrong branch, browser cache, failed Action.",
                "For each, say the cause first — then check with your instructor.",
                "Use this checklist order: branch → Actions → deploy → hard refresh → runtime log.",
            ],
        },
        {
            "num": 6,
            "title": "Write DEPLOY_NOTES.md",
            "summary": "The path in your words — no token or login steps.",
            "directions": [
                "In your Lab Kit, create lessons/<your-slug>/DEPLOY_NOTES.md (template in lessons/_TEMPLATE/).",
                "Write how an edit becomes live on the class site — in your own words.",
                "Do not include tokens, passwords, or “log into Railway” steps. Your instructor should be able to follow your notes.",
            ],
        },
        {
            "num": 7,
            "title": "Phase 4 quiz — ≥70% advances you",
            "summary": "Class-site deploy scenarios. Pass to unlock Phase 5.",
            "directions": [
                "Take the Phase 4 quiz after your notes and debug drill.",
                "Score ≥70% to advance to Phase 5. Review misses, then retake if needed.",
                "Doing check: diagnose one staged “not live” scenario (branch vs failed Action vs cache).",
                "Payoff: after your instructor merges Phase 3 work, your feature shows on the class URL.",
            ],
            "link": {"label": "Open Phase 4 quiz", "href": "/quiz/phase/4"},
        },
    ],
}

SESSION_5_GUIDE = {
    "session_num": 5,
    "phase_num": 5,
    "title": "Phase 5 — Security on a shared class site",
    "time_estimate": "About 2–2.5 hours",
    "intro": (
        "Think like someone protecting a multi-user app. The class site has guestbook messages, "
        "quiz scores, About Me pages, and notes — shared by your whole class. You map assets, "
        "trust boundaries, HTTPS, XSS, secrets, and write a real THREATS.md."
    ),
    "milestones": [
        "Asset list + trust boundaries for the shared class site",
        "HTTPS limits in plain English; XSS + autoescape demo",
        "Secrets stay out of git; PIN is personal",
        "Catch-AI: f-string SQL and |safe on user HTML",
        "THREATS.md filled and defended; quiz ≥70%",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Map assets",
            "summary": "What are we protecting on this class site?",
            "directions": [
                "List assets that matter: guestbook messages, quiz scores, About Me, notes, sign-in PINs.",
                "Write the list down. Be ready to say why each one matters if someone else could read or change it.",
            ],
        },
        {
            "num": 2,
            "title": "Trust boundaries",
            "summary": "Anonymous vs student vs instructor — who sees what?",
            "directions": [
                "For three example actions (e.g. view guestbook, see quiz scores, reset a PIN), say who should be allowed.",
                "Place each action: anonymous visitor, signed-in student, or instructor only.",
                "Call out: a classmate should not guess your PIN or read your scores.",
            ],
        },
        {
            "num": 3,
            "title": "HTTPS — what the lock means",
            "summary": "What it protects — and what it doesn’t.",
            "directions": [
                "Open the class site. Click the lock in the browser bar.",
                "Explain in plain English: HTTPS encrypts traffic in transit.",
                "Also say what it does not mean: it does not mean “nobody can attack the app.”",
            ],
        },
        {
            "num": 4,
            "title": "XSS lab on guestbook",
            "summary": "Submit a script; see autoescape; learn why |safe is dangerous.",
            "directions": [
                "On /guestbook/, submit something like <script>alert('hi')</script>.",
                "What happened? Jinja autoescapes by default — explain why the script didn’t run.",
                "Your instructor shows what |safe on user HTML would break. Never mark untrusted input safe.",
            ],
            "link": {"label": "Open guestbook", "href": "/guestbook/"},
        },
        {
            "num": 5,
            "title": "Secrets hygiene",
            "summary": "If it’s in git, assume the world can read it.",
            "directions": [
                "Show .gitignore — .env should be listed. Never commit secrets.",
                "Your instructor demos git log -p on a safe example — committed secrets stick in history.",
                "Your PIN is yours alone. If it’s leaked or forgotten, ask your instructor to reset it — don’t share PINs.",
            ],
        },
        {
            "num": 6,
            "title": "Catch-AI security",
            "summary": "Spot f-string SQL and |safe before “ship.”",
            "directions": [
                "Catch-AI drill 1: find planted SQL that glues user input into a query with an f-string. Reject it; use placeholders (?, ?).",
                "Catch-AI drill 2: find planted |safe (or equivalent) on user HTML. Reject it.",
                "Catch both before you would commit or demo. Explain why each is dangerous.",
            ],
        },
        {
            "num": 7,
            "title": "Fill THREATS.md",
            "summary": "Use the template sections; defend each one out loud.",
            "directions": [
                "Copy lessons/_TEMPLATE/THREATS.md into lessons/<your-slug>/THREATS.md (or fill the same sections).",
                "Complete every section: Assets, Actors, Attack scenarios (at least 3), Controls that already exist, Gaps.",
                "Submit via PR or as your instructor asks. Defend each section verbally.",
            ],
        },
        {
            "num": 8,
            "title": "Phase 5 quiz — ≥70% advances you",
            "summary": "Shared-site security scenarios. Pass to unlock Phase 6.",
            "directions": [
                "Take the Phase 5 quiz after THREATS.md is approved.",
                "Score ≥70% to advance to Phase 6. Review misses with your instructor, then retake if needed.",
                "Doing checks: Catch-AI SQL injection, Catch-AI |safe, defend THREATS.md sections.",
            ],
            "link": {"label": "Open Phase 5 quiz", "href": "/quiz/phase/5"},
        },
    ],
}

SESSION_6_GUIDE = {
    "session_num": 6,
    "phase_num": 6,
    "title": "Phase 6 — Capstone & final",
    "time_estimate": "About 1–2 weeks wall time (several sessions)",
    "intro": (
        "Plan, build, and explain a feature that is yours. Preferred home: /sandbox/<your-slug>/ "
        "on the class platform. If sandbox isn’t ready, build the same patterns in your Lab Kit "
        "locally. Then quiz, final exam, demo night, and graduation checklist."
    ),
    "milestones": [
        "CAPSTONE.md approved (what / who / success / files)",
        "Working feature: route + DB + template (± HTMX) on sandbox or local",
        "Edge cases shown live; feature README; branch + PR (or sandbox enabled)",
        "Explain every line; Phase 6 quiz ≥70%; final ≥70%; rebuild check",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Scope workshop — CAPSTONE.md",
            "summary": "One short plan before any code. Instructor sign-off required.",
            "directions": [
                "Copy lessons/_TEMPLATE/CAPSTONE.md to lessons/<your-slug>/CAPSTONE.md.",
                "Fill: What it does, Who uses it, What success looks like, Files you expect to touch.",
                "Keep it to about one page. Your instructor signs off on scope before you build.",
            ],
        },
        {
            "num": 2,
            "title": "Build on sandbox or local",
            "summary": "DB → route → template → HTMX; daily commits; batched AI.",
            "directions": [
                "Build under /sandbox/<your-slug>/ on the class site (preferred), or the Lab Kit local track.",
                "Order: database → route → template → HTMX, copying guestbook patterns.",
                "Commit daily. Use AI in batches — one scoped prompt per milestone, not ten micro-prompts.",
                "Every line you keep must be something you can explain.",
            ],
        },
        {
            "num": 3,
            "title": "Edge cases, README, PR",
            "summary": "Empty, long, and <script> — then document and open a PR.",
            "directions": [
                "Show live: empty input, very long text, and <script> in a field.",
                "Write a short feature README: how to use it and how to test it.",
                "Open a PR (or confirm sandbox is enabled). Instructor merges when ready.",
            ],
        },
        {
            "num": 4,
            "title": "Phase 6 quiz — ≥70%",
            "summary": "Capstone hygiene quiz before the final.",
            "directions": [
                "Take the Phase 6 quiz at /quiz/phase/6.",
                "Score ≥70% before you sit the final. Review misses with your instructor if needed.",
            ],
            "link": {"label": "Open Phase 6 quiz", "href": "/quiz/phase/6"},
        },
        {
            "num": 5,
            "title": "Final exam — ≥70%",
            "summary": "Synthesis across the course. Locked until phase quizzes are passed.",
            "directions": [
                "All phase quizzes must be passed at ≥70% before the final unlocks.",
                "Take the final at /quiz/final — no lookups. Pass at ≥70%.",
            ],
            "link": {"label": "Quiz dashboard", "href": "/quiz/"},
        },
        {
            "num": 6,
            "title": "Demo night + definition of done",
            "summary": "Explain every line. Graduation needs all four pillars.",
            "directions": [
                "You drive the demo. Walk every file. Any line you can’t explain gets removed or rewritten.",
                "Rebuild check: your instructor picks one function; you rebuild it from a blank file in about 10 minutes.",
                "Definition of done: CAPSTONE.md approved + working feature + edge cases + PR/sandbox + README + explain every line + Phase 6 quiz ≥70% + final ≥70% + rebuild check.",
                "Celebrate — you shipped something real on the class platform.",
            ],
        },
    ],
}

SESSION_GUIDES: dict[int, dict] = {
    1: {**START_GUIDE, "session_num": 1, "phase_num": 1},
    2: SESSION_2_GUIDE,
    3: SESSION_3_GUIDE,
    4: SESSION_4_GUIDE,
    5: SESSION_5_GUIDE,
    6: SESSION_6_GUIDE,
}


def session_url(session_num: int) -> str:
    if session_num == 1:
        return "/start"
    return f"/session/{session_num}"


def session_unlocked(session_num: int, unlocked_phase: int, is_instructor: bool, signed_in: bool) -> bool:
    if is_instructor:
        return True
    if session_num == 1:
        return True
    if not signed_in:
        return False
    return unlocked_phase >= session_num


def _session_short_title(num: int, title: str) -> str:
    for prefix in (f"Phase {num} — ", f"Session {num} — "):
        if title.startswith(prefix):
            return title[len(prefix) :]
    return title


def sessions_for_nav(unlocked_phase: int, is_instructor: bool, signed_in: bool) -> list[dict]:
    out = [
        {
            "num": 0,
            "title": "Phase 0 — Meet your tools",
            "short_title": "Meet your tools",
            "href": "/tools",
            "phase_num": 0,
            "unlocked": True,
        }
    ]
    for num in sorted(SESSION_GUIDES):
        guide = SESSION_GUIDES[num]
        title = guide["title"]
        out.append(
            {
                "num": num,
                "title": title,
                "short_title": _session_short_title(num, title),
                "href": session_url(num),
                "phase_num": guide.get("phase_num", num),
                "unlocked": session_unlocked(num, unlocked_phase, is_instructor, signed_in),
            }
        )
    return out
