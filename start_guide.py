"""Plain-English Phase 1 directions shown at /start and on the course home checklist.

Student-facing steps only. Instructor runbooks live in DEPLOY.md / admin — not here.
"""

START_GUIDE = {
    "title": "Phase 1 — Start here",
    "time_estimate": "About 2–2.5 hours with your instructor (can split across sessions)",
    "intro": (
        "Install your tools, run your first Python script, try AI once the right way, "
        "and sign in on the class site. Pass the Phase 1 quiz (≥70%) to unlock Phase 2."
    ),
    "milestones": [
        "Cursor and Python installed; `python --version` works",
        "Signed in on the class site with your name and PIN",
        "hello.py typed by you (no AI), run successfully, one error fixed",
        "One AI-assisted script where you can explain every line",
        "Can describe add / commit / push in your own words",
        "Phase 1 quiz passed (≥70%)",
    ],
    "steps": [
        {
            "num": 1,
            "title": "Install Cursor and Python",
            "summary": "Cursor is the editor. Python runs your code — Cursor does not include Python.",
            "directions": [
                "Install **Cursor** from https://cursor.com",
                "Install **Python 3** from https://python.org/downloads/ (Windows: check **Add Python to PATH**).",
                "Open Cursor → Terminal. Run `python --version` — you must see a version number.",
                "Run `git --version`. If it fails, install Git from https://git-scm.com/downloads once.",
                "Open the **Cursor usage dashboard** (so you know your Hobby plan budget). Ask your instructor if you can't find it.",
            ],
            "link": {"label": "Download Cursor", "href": "https://cursor.com"},
        },
        {
            "num": 2,
            "title": "Sign in on the class site",
            "summary": "Your instructor gives you the class URL, your name, and your PIN.",
            "directions": [
                "Open the class URL your instructor gives you.",
                "Click **Sign in** → choose **your name** → enter **your PIN** → Continue.",
                "Course Home should show your name. Your PIN is personal — don't share it.",
            ],
            "link": {"label": "Go to Sign in", "href": "/login"},
        },
        {
            "num": 3,
            "title": "Type and run hello.py (no AI)",
            "summary": "You type every character. Predict before you run.",
            "directions": [
                "Open the practice folder your instructor gives you (Lab Kit), or create a new folder and open it in Cursor.",
                "Create `lessons/yourname/hello.py`.",
                'Type yourself: `print("Hello, world!")` and `print("I typed this myself.")`',
                "Before you run: say out loud what you think will print.",
                "Terminal → `python lessons/yourname/hello.py` — both lines must print.",
                "Break it on purpose (delete a quote), run again, **read the error**, then fix it.",
            ],
        },
        {
            "num": 4,
            "title": "AI once — responsibly",
            "summary": "One small AI task. You must explain every line before you keep it.",
            "directions": [
                "In Cursor, use Ask or Composer **once** for a tiny script (example: ask for a script that asks your favorite color and prints a reply).",
                "Save it under `lessons/yourname/` (e.g. `favorite_color.py`).",
                "Add a short comment above each line in your own words.",
                "Explain every line to your instructor before you run it.",
                "Check the Cursor usage dashboard again — know when typing is free vs when Agent costs budget.",
            ],
        },
        {
            "num": 5,
            "title": "About Me on the class site",
            "summary": "A short personal page on the class site — no deploy tokens, no waiting on Actions.",
            "directions": [
                "Stay signed in. Open **About Me** from the nav (or `/aboutme/`).",
                "With your instructor, put your name and 2–3 sentences about you on the class site.",
                "Refresh and confirm your words show up. (An in-browser edit form is the long-term path; your instructor will show you today's exact clicks.)",
            ],
            "link": {"label": "Open About Me", "href": "/aboutme/"},
        },
        {
            "num": 6,
            "title": "Git words + one commit",
            "summary": "Learn add / commit / push. Practice one save in your practice folder.",
            "directions": [
                "With your instructor: open Cursor **Source Control**.",
                "Stage (`add`) your `hello.py` change, write a short commit message, commit.",
                "If your practice folder is on GitHub, push. If not, commit locally is enough for today.",
                "In your own words, tell your instructor what **add**, **commit**, and **push** mean.",
            ],
        },
        {
            "num": 7,
            "title": "Phase 1 quiz — pass to unlock Phase 2",
            "summary": "You need 70% or higher. Passing unlocks Phase 2.",
            "directions": [
                "Stay signed in. Open the Phase 1 quiz.",
                "Answer every question. You can retake if needed.",
                "Score **≥70%** to advance. Course Home will unlock Phase 2 when you pass.",
            ],
            "link": {"label": "Take Phase 1 quiz", "href": "/quiz/phase/1"},
        },
    ],
}

SETUP_STEPS = [
    {
        "id": "tools",
        "step_num": 1,
        "label": "Install Cursor and Python",
        "manual": True,
        "link": START_GUIDE["steps"][0]["link"],
    },
    {
        "id": "signin",
        "step_num": 2,
        "label": "Sign in on the class site",
        "manual": False,
        "link": START_GUIDE["steps"][1]["link"],
    },
    {
        "id": "hello",
        "step_num": 3,
        "label": "Type and run hello.py yourself",
        "manual": True,
    },
    {
        "id": "ai_once",
        "step_num": 4,
        "label": "AI once — explain every line",
        "manual": True,
    },
    {
        "id": "aboutme",
        "step_num": 5,
        "label": "About Me on the class site",
        "manual": True,
        "link": START_GUIDE["steps"][4]["link"],
    },
    {
        "id": "git_words",
        "step_num": 6,
        "label": "Git words + one commit",
        "manual": True,
    },
    {
        "id": "phase1_quiz",
        "step_num": 7,
        "label": "Pass Phase 1 quiz (≥70%)",
        "manual": True,
        "link": START_GUIDE["steps"][6]["link"],
    },
]
