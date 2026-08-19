"""Plain-English Phase 1 directions shown at /start and on the course home checklist.

Student steps are in START_GUIDE["steps"]. Fedora/Linux instructor notes are
instructor-only in the session template (instructor_setup + step.instructor).
"""

START_GUIDE = {
    "title": "Phase 1 — Start here",
    "time_estimate": "About 2–2.5 hours with your instructor (can split across sessions)",
    "intro": (
        "Install your tools, run your first Python script, try AI once the right way, "
        "and sign in on the class site. Pass the Phase 1 quiz (≥70%) to unlock Phase 2."
    ),
    "instructor_setup": [
        "A stuck Fedora system update (`dnf update`, `dnf upgrade`, or GNOME Software) does **not** block Phase 1. Only Cursor, Python 3, and Git are required.",
        "Do **not** send Fedora students to python.org — that fights the distro Python. Check `python3 --version` first; Fedora usually already has it.",
        "If `python` is missing but `python3` works: `sudo dnf install python-unversioned-command` so later `python hello.py` steps match the rest of the course.",
        "Install only what is missing: `sudo dnf install python3 python3-pip git python-unversioned-command fuse`. Skip a full `dnf update` if it is failing.",
        "If `dnf update` 404s or says the release is no longer supported, the laptop is likely on an EOL Fedora. Check `cat /etc/fedora-release`. If `python3` and `git` already work, continue class; upgrading Fedora is an instructor job, not a student Day-1 task.",
        "Cursor on Linux is the **AppImage** from https://cursor.com. `chmod +x` the file, then run it. If it will not start, install FUSE (`sudo dnf install fuse`) and retry.",
        "Fedora Silverblue / Kinoite: do not use `dnf`. Python is usually already there; Cursor is still the AppImage.",
    ],
    "milestones": [
        "Cursor and Python installed; `python --version` or `python3 --version` works",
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
                "Install **Cursor** from https://cursor.com. On Fedora or other Linux, download the **Linux AppImage** (not the Windows installer).",
                "**Windows / macOS:** install **Python 3** from https://python.org/downloads/ (Windows: check **Add Python to PATH**).",
                "**Fedora / Linux:** in a terminal run `python3 --version`. If you see a version, Python is already installed — skip python.org. A stuck Fedora update is OK; this course does not need `dnf update`.",
                "If Fedora is missing Python or Git: `sudo dnf install python3 python3-pip git python-unversioned-command`. Install those packages only — do not wait for a full system update.",
                "Open Cursor → Terminal. Run `python --version` (if that fails, `python3 --version`) — you must see a version number.",
                "Run `git --version`. If it fails: Fedora uses the `dnf install` line above; Windows/macOS use https://git-scm.com/downloads once.",
                "Open the **Cursor usage dashboard** (so you know your Hobby plan budget). Ask your instructor if you can't find it.",
            ],
            "instructor": [
                "If Fedora Software / `dnf update` is stuck: ignore it for class. Verify `python3 --version` and `git --version`, then the Cursor AppImage.",
                "If `dnf` itself 404s (EOL Fedora): stay on course if Python and Git already work. Do not spend Day 1 migrating the OS unless those commands fail.",
                "If the AppImage will not run: `chmod +x Cursor-*.AppImage`, then `sudo dnf install fuse` and run it again.",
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
                "Terminal → `python lessons/yourname/hello.py` (or `python3` if `python` is not found) — both lines must print.",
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
                "Stay signed in. Open **About Me** from the nav.",
                "Click **Edit About Me** — write 2–3 sentences about you.",
                "Save, then refresh. Your page is live at `/aboutme/yourslug` on the class site (no deploy wait).",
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
