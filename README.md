# Tablemates

Tablemates is a dating product for early-career professionals that replaces swiping with a seat at a small hosted table of six at a public café. Seats go through a transparent queue that money cannot jump. After the table, each person privately marks up to two tablemates they would like to see again. **Nothing is shown to anyone unless the interest is mutual**: there is no rejection signal, no group chat, and no contact without a mutual pick. Matches can then message. The first table is free, and after that a seat costs ₹299.

## Build status

CP1 local walking skeleton: landing page, database-backed `/healthz`, security headers, maintenance mode, and custom error pages. Login and the product loop are not implemented yet. Public URL and E4 deployment evidence are pending the owner gate. Every person, venue and payment in the planned demo is fictional.

The owner approved the decisions in `IMPLEMENTATION.md` §1. Implementation follows its checkpoints; see [decisions](docs/DECISIONS.md) and [journey notes](docs/JOURNEY_NOTES.md).

## Run locally (Windows PowerShell)

Python 3.10–3.13 is supported; `.python-version` selects 3.12 for hosting. This machine has Python 3.11.9 from the Microsoft Store and no `py` launcher. For a fresh checkout on this machine:

```powershell
$pythonExe = (Get-ItemProperty 'HKCU:\Software\Python\PythonCore\3.11\InstallPath').ExecutablePath
& $pythonExe -m venv .venv
```

On machines with the Python launcher, use `py -3.12 -m venv .venv` instead. Then:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -c "from pathlib import Path; import secrets; p=Path('.env'); p.write_text(p.read_text().replace('replace-with-a-random-secret', secrets.token_urlsafe(50)))"
python manage.py migrate
python manage.py createcachetable
python manage.py collectstatic --noinput
python manage.py test
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. If activation is blocked by PowerShell policy, use `.\.venv\Scripts\python.exe` in place of `python`; activation is optional. The Codex sandbox cannot launch this Store Python, so Python commands need the approved execution outside the sandbox.

Copy `.env.example` only for initial setup; keep an existing `.env`. `.env.local` overrides `.env`; process variables override both. The helper accepts literal `KEY=value`, optional matching quotes, and full-line comments. It does not run shell code, expand variables, or parse inline comments. Do not put a production database URL into your local test environment.

## Deployment and configuration

Follow [the deployment runbook](docs/DEPLOY.md). Vercel/Neon account creation, the remote repository, deployment, and phone/laptop checks belong to the owner. No remote has been created or configured by the agent.

`DEBUG` defaults to off. Set a random `SECRET_KEY`, explicit `ALLOWED_HOSTS`, and HTTPS `CSRF_TRUSTED_ORIGINS` in production. Without `DATABASE_URL`, local development and the PythonAnywhere fallback use SQLite; on Vercel a missing database URL fails startup. `/healthz` performs `SELECT 1`, returns `ok`, `db`, and `version`, and uses HTTP 503 when the database is unavailable. It does not prove migrations have run.

`MAINTENANCE_MODE=1` returns 503 for `/login`, `/demo/*` and `/app/*`, while public pages remain available. Redeploy on Vercel after changing it. No Django admin is installed.

## Third-party inventory

| Direct dependency | Purpose | License |
|---|---|---|
| Django 5.2 LTS | Views, templates, ORM, sessions, CSRF, tests | BSD-3-Clause |
| WhiteNoise 6.x | Static files locally and on the fallback host | MIT |
| dj-database-url 2.x | Parse the production Postgres URL | BSD |
| psycopg 3.x with binary distribution | Postgres driver | LGPL-3.0 |

Their transitive dependencies are installed by pip. No UI kit, external fonts, CDN dependencies, or extra direct packages are used.

## AI use and limitations

OpenAI Codex generated the CP1 code from the owner's approved plan and ran local checks. Owner review and deployed acceptance are pending. The supplied planning documents are preserved as received; the owner's final disclosure and submission answers remain theirs to write.

This checkpoint is a foundation, not the completed demo. The local suite uses SQLite; live Postgres connectivity, hosting limits, device checks and cold-start timings require deployment evidence. Final business, safety, code-tour and evaluator documentation is scheduled in the plan.

Author: Saksham.
