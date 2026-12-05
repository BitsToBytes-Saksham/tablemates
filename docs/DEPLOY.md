# Deployment runbook

## A. Vercel with Neon (owner)

1. Create the public GitHub repository and Vercel Hobby account yourself. Review whether to publish `docs/foundation/`, which includes assignment text. The code does not require those documents. Add your remote and push `main`. No remote or account has been created by Codex.
2. Import the repository into Vercel, with the repository root as the project root. It detects `manage.py` and `tablemates.wsgi.application`; `STATIC_ROOT` triggers automatic `collectstatic`. No custom build command is needed. See [official Django integration](https://vercel.com/docs/frameworks/full-stack/django).
3. Add Neon from the project's Storage/Marketplace integration on the free plan. Connect it to production and use its **pooled Postgres connection string** as `DATABASE_URL`. Confirm the current free limits and terms in the dashboards; do not upgrade to a paid plan.
4. Set production environment variables before deploying:

   | Variable | Value |
   |---|---|
   | `SECRET_KEY` | Random string of at least 50 characters; keep private |
   | `DEBUG` | `0` |
   | `ALLOWED_HOSTS` | Your exact `<project>.vercel.app` hostname, no scheme |
   | `CSRF_TRUSTED_ORIGINS` | `https://<project>.vercel.app` |
   | `DATABASE_URL` | Neon's pooled Postgres URL including `sslmode=require` |
   | `MAINTENANCE_MODE` | `0` |
   | `VERSION` | `CP1` |

   Vercel supplies `VERCEL=1`; do not override it with the local example's `0`. Separate multiple hosts/origins with commas. Keep production variables out of preview deployments; work on `main` as specified.

5. In a **separate PowerShell window**, use the local virtual environment and load production settings privately into `.env.local` (ignored by Git). Copy from the dashboards, or use an already installed Vercel CLI to pull **production** variables: `vercel env pull .env.local --environment=production`. Include `DEBUG=0`, the production host/origin, secret, database URL and version. **For migrations, set the local `DATABASE_URL` to Neon's direct (unpooled) connection string**, including `sslmode=require`. If you pulled Vercel's variables, replace the pooled URL in `.env.local` with the direct URL from Neon's connection dialog before running the commands below. Keep Vercel's runtime `DATABASE_URL` pooled; PostgreSQL settings disable server-side cursors for transaction-pool compatibility. Never paste the file contents into chat or commit it. Process variables override the file; start from a clean shell without an existing `DATABASE_URL` override.

   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py createcachetable
   .\.venv\Scripts\python.exe manage.py check --deploy
   ```

   The only expected warnings are `security.W005` and `security.W021`, explained in [DECISIONS.md](DECISIONS.md). Stop on any other warning or error. Do not run the test suite against production. Remove the local `.env.local` after migrations to return to your SQLite development settings (keep secrets in the hosting dashboard).

6. Deploy/redeploy on Vercel. Open `/` and `/healthz` over HTTPS; health must show `"ok": true`, `"db": true`, `"version": "CP1"`. An HTTP request must redirect to HTTPS. Check the CSS loads. A database health response proves connectivity, not migration completeness.
7. Open both routes on a laptop and a phone, ideally on separate networks/fresh browsers. Record the URL, IST time, devices/browsers, first-load timing, and usage **before and after 10 page loads** (Vercel invocations/active CPU and Neon compute) in [ACCEPTANCE_LOG.md](ACCEPTANCE_LOG.md). Do not invent measurements. Check that Hobby's personal/non-commercial terms fit this unpaid assignment with only simulated payments.
8. Share the URL and observed results and reply **continue** at the CP1 owner gate. The agent can then verify the URL, complete the checkpoint record and commit, and move to CP2 if all done-when criteria pass.

Later schema changes: run additive migrations against production before pushing code that needs them. Environment changes, including maintenance mode, require redeployment. CP7 adds the separate-test-database run, overnight cold start, wipe drill and usage after three guide runs. Never flush a live database as part of CP1.

If Django detection, database connectivity or requests fail, record the actual failure, then follow the approved fallback below. Do not claim E4 passed or switch hosts merely because deployment has not happened yet.

## B. PythonAnywhere fallback (only if E4 fails on Vercel)

The owner creates a free PythonAnywhere account and checks its current Python versions and expiry. In the host's Bash console (these commands run on Linux, not the Windows workstation):

```bash
git clone https://github.com/<you>/tablemates.git
cd tablemates
python3.12 -m venv ~/.venvs/tablemates
source ~/.venvs/tablemates/bin/activate
pip install -r requirements.txt
```

Create `.env` privately with `SECRET_KEY`, `DEBUG=0`, `ALLOWED_HOSTS=<username>.pythonanywhere.com`, `CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com`, `MAINTENANCE_MODE=0`, `VERSION=CP1`. Omit `DATABASE_URL` and `VERCEL` to use persistent SQLite. Run:

```bash
python manage.py migrate
python manage.py createcachetable
python manage.py collectstatic --noinput
python manage.py check --deploy
```

In the Web tab, create a manually configured web app with the same Python version and virtual environment. Set the WSGI configuration (replace `<you>`):

```python
import sys
sys.path.insert(0, "/home/<you>/tablemates")
from tablemates.wsgi import application
```

Enable Force HTTPS if offered, reload, and perform the same phone/laptop, health, and timing checks. Record the actual expiry/renewal date in the acceptance log; owner renewal reminders are still to be arranged. Updates use `git pull`, migrations, `collectstatic`, then reload.

## Local production-settings check

This uses local SQLite; it does not contact or validate Neon. Start a PowerShell window without `.env.local`, then:

```powershell
$env:DEBUG = '0'
$env:ALLOWED_HOSTS = 'example.invalid'
$env:CSRF_TRUSTED_ORIGINS = 'https://example.invalid'
$env:DATABASE_URL = ''
.\.venv\Scripts\python.exe manage.py check --deploy
```

The locally generated secret stays in ignored `.env`. Close that window afterwards so production-mode settings do not interfere with `runserver`.
