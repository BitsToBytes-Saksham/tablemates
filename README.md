# Tablemates

Tablemates is a dating product for early-career professionals that replaces swiping with a seat at a small hosted table of six at a public café. Seats go through a transparent queue that money cannot jump. After the table, each person privately marks up to two tablemates they would like to see again. **Nothing is shown to anyone unless the interest is mutual**: there is no rejection signal, no group chat, and no contact without a mutual pick. Matches can then message. The first table is free, and after that a seat costs ₹299.

## Build status

The **CP7 build is live** at **<https://tablemates-zeta.vercel.app/>**: private demo sandboxes, seating and queue explanations, credit confirmation, simulated checkout/refunds, reveal, check-in, private picks, mutual results, messages/unmatch, safety reports, appeals and moderation. Public information pages and keyboard/mobile checks are complete. Every person, venue and payment is fictional. **CP7 is closed with documented verification exceptions**, under the owner's 8 December delegation. Code freeze now applies: only fixes for failing acceptance criteria. CP8 acceptance work has not started; no submission is claimed.

The owner approved the earlier phone checks and extended the deadline on 8 December, without specifying a replacement date. The incomplete full PostgreSQL run, combined overnight-resume measurement and Neon billing usage are accepted evidence gaps, not claimed passes. Tests, live observations and the closure rationale are recorded in [ACCEPTANCE_LOG.md](docs/ACCEPTANCE_LOG.md). The repository remains private until CP9.

Published fictional demo credentials (each login creates a new private sandbox):

| User ID | Password |
|---|---|
| priya.demo | tablemates-priya |
| arjun.demo | tablemates-arjun |
| vikram.demo | tablemates-vikram |
| moderator.demo | tablemates-moderator |

The owner approved the decisions in `IMPLEMENTATION.md` §1. Implementation follows its checkpoints; see [decisions](docs/DECISIONS.md) and [journey notes](docs/JOURNEY_NOTES.md).

## Core-loop walkthrough

1. Open the live landing page and choose **Try as Priya**.
2. Request the first (evening) table, then **Skip to: seating** and **Confirm with free credit**.
3. **Skip to: reveal**, then **Meet your table** to see five tablemates and the fictional venue.
4. **Skip to: table starts**. Enter the displayed demo host code **4821** and choose **Check in**.
5. **Skip to: table ends (picks open)**, open **Make private picks**, choose **See again: Arjun**, and **Save private picks**.
6. **Skip to: results**. Open **Message Arjun**, enter fictional text, and send it.
7. Switch to **Vikram** to see queue position **#2** and its explanation.

For a choice not returned, use **Meera** in a fresh sandbox. The approved script has Kabir pick Priya, so picking Kabir is mutual; the contradictory older acceptance example is documented in DECISIONS.md. The scripted opener is labelled and shares the message-rate budget.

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

Follow [the deployment runbook](docs/DEPLOY.md) for the CLI workflow actually used. With the owner's authorization and browser sign-ins, Codex created the private GitHub repository, connected it to Vercel Hobby, created Neon Free in Singapore, and deployed production. The repository stays private until CP9. Pushes to `main` deploy production; other branches do not trigger deployments. The owner performs the phone check.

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

OpenAI Codex generated the checkpoint code from the owner's approved plan, ran local checks, and performed the authorized deployment and live checks. The timed CP4 phone acceptance is pending. The foundation source documents were removed before the first push at the owner's request; the remaining planning documents are preserved. The owner's final disclosure and submission answers remain theirs to write.

This checkpoint is a foundation, not the completed demo. The local suite uses SQLite; production migrations and Postgres connectivity have passed. See [the acceptance log](docs/ACCEPTANCE_LOG.md) for measured timings and the limits of free-tier usage reporting. The phone check, Neon dashboard figures, and later CP7 cold-start/wipe evidence remain separate requirements. Final business, safety, code-tour and evaluator documentation is scheduled in the plan.

Author: Saksham.
