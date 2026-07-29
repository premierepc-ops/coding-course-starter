# Deploy — instructor class platform only

Students **never** deploy. They never receive a `RAILWAY_TOKEN`.

```
premierepc-ops/coding-course-starter (this repo)
        │
        ▼
Instructor Railway project (service web + /data volume)
        │
        ▼
Class URL  (quizzes, About Me, sandbox, guides)
```

## One-time Railway setup

1. Create / open the **class** Railway project (one for the whole cohort).  
2. Service `web`, volume at `/data`.  
3. Variables: `SECRET_KEY`, `INSTRUCTOR_PASSWORD`, `DATA_DIR=/data`, `PORT=8080`.  
4. Connect **this org repo** via Railway Source **or** GitHub Actions with a project token stored only on the **instructor** repo.  
5. Confirm `{URL}/healthz` → `ok`.

## Day-to-day

1. Edit platform code on a branch.  
2. Merge to `main`.  
3. Deploy runs → class site updates for everyone.  
4. Enroll students at `/admin/roster` — no deploy per student.

## What students do instead

- Sign in on the class URL  
- Practice in Lab Kit locally (`lessons/<slug>/`)  
- Edit About Me on the class site  
- Build Phase 3+ work in `/sandbox/<slug>/`  

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `/healthz` fails | Check Railway deploy logs; `PORT` and start command |
| Quiz scores vanish after redeploy | Volume not mounted / `DATA_DIR` wrong |
| Student can’t sign in | Enroll them on `/admin/roster`; reset PIN |
| Old “RAILWAY_TOKEN on student repo” docs | Obsolete — see `ARCHITECTURE.md` |
