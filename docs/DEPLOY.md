# Deployment runbook

## A. Actual CP1 deployment

Production: <https://tablemates-zeta.vercel.app/>. Repository: <https://github.com/BitsToBytes-Saksham/tablemates> (private until CP9).

The owner authorized setup using their accounts, free plans only, production environments only, and no production flush/reset. They confirmed Vercel Hobby's personal/non-commercial terms fit this unpaid assignment. No paid feature was enabled.

### 1. Tools and accounts

Verified GitHub CLI 2.86.0 and its existing login. Updated Node 20.17.0 to 20.20.2 with the owner's Windows approval, then installed Vercel CLI 68.6.0 and Neon CLI 9.15.0:

~~~powershell
winget upgrade --id OpenJS.NodeJS.20 --exact --accept-source-agreements --accept-package-agreements --disable-interactivity --silent
npm install --global vercel neonctl
vercel login
neonctl auth
~~~

The owner completed browser sign-ins. On this machine, CLI shims also live under $env:APPDATA\npm. Vercel's team listing confirmed Hobby scope bitstobytes-sakshams-projects; Neon's organization listing confirmed Free organization org-royal-wave-47816373.

### 2. Private repository and Vercel project

After local tests, created the private repository and pushed main:

~~~powershell
gh repo create tablemates --private --source . --remote origin --push
vercel project create tablemates --scope bitstobytes-sakshams-projects
vercel link --yes --project tablemates --scope bitstobytes-sakshams-projects
vercel git connect https://github.com/BitsToBytes-Saksham/tablemates.git --yes --project tablemates --scope bitstobytes-sakshams-projects
vercel project update tablemates --framework django --git-branch main --scope bitstobytes-sakshams-projects
~~~

Setting the production branch before connecting Git failed once with git_not_connected; connecting first fixed it. No additional GitHub app approval was needed. The link command automatically created a local credential file; it was removed without displaying its contents. Do not pull production environment values into local files.

The foundation source directory was removed from all history before the first push. The other foundation files are retained. Keep the repository private until CP9.

vercel.json selects Singapore (sin1) and automatic Git deployments from main only. It explicitly includes core/templates/** for tablemates/wsgi.py: Vercel's Python builder otherwise excludes **/public/**, including the landing template. The first deploy's landing 500 was fixed with that single targeted change. See [DECISIONS.md](DECISIONS.md).

The project root, manage.py and WSGI_APPLICATION allow automatic Django detection. STATIC_ROOT enables automatic collectstatic. No custom build command is needed. The observed build used Python 3.12 and Django 5.2.20. The build location is separate from the verified Singapore function runtime.

### 3. Free Neon project

Created the project on the verified Free organization, capturing output and displaying only non-secret identifiers:

~~~powershell
neonctl projects create --name tablemates --org-id org-royal-wave-47816373 --region-id aws-ap-southeast-1 --pg-version 17 --no-secrets --output json
~~~

Project ID: icy-mouse-89852277. Region: AWS Singapore. PostgreSQL: 17.

Retrieved both connection strings into process variables by capturing the output of neonctl connection-string --project-id icy-mouse-89852277, and the same command with --pooled. Never display that output or write it to a file.

### 4. Production environment variables

Generated SECRET_KEY locally from 64 cryptographically random bytes encoded as Base64. For each variable, piped its in-memory value to vercel env add with --environment production, --yes, the project and scope. SECRET_KEY and DATABASE_URL use --type secret; the rest use --type config. Command output was captured; only names and success statuses were displayed.

| Variable | Production value |
|---|---|
| SECRET_KEY | Generated secret; value intentionally omitted |
| DATABASE_URL | Neon's pooled connection; value intentionally omitted |
| DEBUG | 0 |
| ALLOWED_HOSTS | tablemates-zeta.vercel.app |
| CSRF_TRUSTED_ORIGINS | https://tablemates-zeta.vercel.app |
| MAINTENANCE_MODE | 0 |
| VERSION | CP7 |

The hostname was read from the project's domains API, not guessed. Vercel supplies VERCEL=1. No preview/development variables were configured. Per-deployment hostnames are intentionally not allowed Django hosts; use the canonical production domain.

Never put secret values in --value arguments, literal commands, files, chat, or logs.

### 5. Migrations through the direct connection

Use Neon's **direct (unpooled) connection string**, with SSL required, held only in the process environment. During setup, the same process held the generated signing key and production configuration, assigned the direct URL to DATABASE_URL, and ran:

~~~powershell
.\.venv\Scripts\python.exe manage.py migrate --noinput
.\.venv\Scripts\python.exe manage.py createcachetable
.\.venv\Scripts\python.exe manage.py check --deploy
~~~

All three succeeded. Only security.W005 and security.W021 remained, explained in [DECISIONS.md](DECISIONS.md). A finally block restored/cleared process environment values and removed the in-memory key/connection variables.

Do not store production connections in .env or .env.local. Never run tests against production. Runtime continues to use the pooled URL with DISABLE_SERVER_SIDE_CURSORS=True and CONN_MAX_AGE=0. No production data was flushed or reset. Later additive migrations use this direct-connection procedure before pushing code that needs them.

### 6. Upload checks and production deployment

.vercelignore mirrors .gitignore. Before every CLI deployment:

~~~powershell
vercel deploy --prod --dry --json --scope bitstobytes-sakshams-projects
~~~

Inspect its files array: no .venv, .env, .env.local, .vercel, SQLite files, __pycache__, or staticfiles entries may be uploaded. The staticfiles pattern has no trailing slash because the CLI otherwise retained an empty directory stub. .env.example is deliberately allowed and contains placeholders.

After the dry run and local tests:

~~~powershell
vercel deploy --prod --yes --scope bitstobytes-sakshams-projects
~~~

The deployment used the Hobby basic build machine. No paid build option was requested. Subsequent pushes to main trigger production deployment automatically.

### 7. Verification and usage

Use ordinary unauthenticated HTTP requests to the canonical domain so a protection bypass cannot conceal access problems:

~~~powershell
curl.exe --fail --silent --show-error --output NUL --write-out 'status=%{http_code} total=%{time_total}s ttfb=%{time_starttransfer}s\n' https://tablemates-zeta.vercel.app/
curl.exe --fail --silent --show-error https://tablemates-zeta.vercel.app/healthz
curl.exe --silent --show-error --output NUL --write-out 'status=%{http_code} redirect=%{redirect_url}\n' http://tablemates-zeta.vercel.app/
curl.exe --fail --silent --show-error --output NUL --write-out 'css=%{http_code}\n' https://tablemates-zeta.vercel.app/static/core/app.css
~~~

Expected for the current build: HTML 200; health ok=true, db=true, version=CP7; HTTP 308 to HTTPS; CSS 200. Health proves connectivity; completed migrations are recorded separately.

A new deployment may already be warm because Vercel requests it automatically. Check functionStartType in recent invocation metadata before calling a curl sample cold.

For the CP1 database-cold check, read the compute state through `neonctl api /projects/icy-mouse-89852277/endpoints --output json`, capturing the response and displaying only state/region fields. This control-plane read does not open a database connection. Neon reported `idle`; the subsequent health curl took 2.066121 s, followed by a warm repeat of 0.943488 s. Vercel classified both function invocations as hot, so this is specifically a database cold-resume measurement. The overnight combined cold-start test remains for CP7.

Vercel billing usage --json --scope bitstobytes-sakshams-projects returns Hobby **team-wide rolling-30-day totals**. Project grouping was rejected; one retry without grouping succeeded. Record exact snapshots before/after ten HTML GETs. Reporting is delayed and account-wide, so do not attribute the difference exclusively to those requests.

Neon's /consumption_history/v2/projects API returned: "This endpoint is not available. It is included with Launch plans and above." Do not upgrade. The owner must collect Neon dashboard figures around a fresh ten-load run if no before snapshot exists. Never estimate.

Recent runtime diagnostics use vercel logs --environment production --json, scoped to the project. Invocation metadata uses vercel logs function-invocations. The default 30-minute window works on Hobby; a two-hour query was rejected. Capture and redact potentially sensitive output before displaying it. No DEBUG change is needed.

### 8. Owner gate and failure rule

Exact observations and failures are in [ACCEPTANCE_LOG.md](ACCEPTANCE_LOG.md). The owner approved CP1 and CP4 continuation and explicitly delegated CP7 closure on 8 December. CP7 closes with the documented evidence exceptions; CP8 awaits a separate continuation. A deployment alone does not close an owner gate.

Record an operation's actual failure, try its obvious fix once, then stop if unresolved. A fallback requires recorded Vercel failure. Do not change providers because an approval or free-tier metric is unavailable.

## B. PythonAnywhere fallback (not used)

The Vercel template correction succeeded, so no PythonAnywhere account or app was created. If an unresolved Vercel failure requires fallback, record it first and keep to the free plan.

On the host's Linux Bash console, clone the repository using authorized private-repository access, create a Python 3.12 virtual environment, and install requirements.txt. Configure the secret and DEBUG=0 directly in the hosting environment, with the exact HTTPS host/origin, MAINTENANCE_MODE=0 and VERSION=CP1. Omit DATABASE_URL and VERCEL for persistent SQLite.

Run migrate, createcachetable, collectstatic --noinput, and check --deploy. Configure the same virtualenv and tablemates.wsgi.application in the Web tab, enable HTTPS, and reload. Repeat the acceptance checks and record the actual expiry/renewal date. Never reset production as a deployment step.

## CP4 deployment update — 7 December 2026

The same Hobby project, Neon Free project, Singapore regions and canonical domain were retained. Production now has core migrations 0001–0003 and VERSION=CP4.

Captured the direct Neon connection into memory, set only the management process environment, and ran migrate --plan, migrate --noinput, createcachetable and check --deploy. The plan contained only new tables, fields and constraints. All migrations passed; the existing cache table was retained. W005/W021 remained the only documented deploy warnings. The temporary management signing key was never sent to Vercel; its existing signing key stayed unchanged. Environment values were restored/cleared in a finally block.

Updated only the production VERSION variable through stdin, checked the dry-run upload list (81 permitted files; no environment files, virtualenv, local databases or collected staticfiles), then ran vercel deploy --prod --yes in the existing scope. Deployment dpl_3WZAfs7iSui5pcujCGSRMSsULr5K reached READY and was assigned to the canonical domain. No fallback, upgrade or production data reset was used.

Public landing, CSS and /healthz passed; health returned ok=true, db=true, version=CP4. The complete live core loop was exercised in a fresh private sandbox. See the acceptance log for exact timings and the still-pending owner phone run. The Git push after this checkpoint uses the same already-migrated schema.

## CP7 deployment update — 8 December 2026

Applied additive migration `core.0004_auditlog_report` using the direct Neon connection held only in the management process. The cache table was retained. `check --deploy` reported only the existing W005/W021 warnings. Production signing credentials were unchanged; temporary management configuration was restored/cleared in `finally`.

Updated production VERSION to CP7 through stdin. `.vercelignore` still mirrors `.gitignore`; `vercel deploy --prod --dry --json` contained 100 permitted files. Deployed with the same `vercel deploy --prod --yes --scope bitstobytes-sakshams-projects` command. Deployment `dpl_7U1h3ygDWhCSSZyKP328qCtGrSJS` reached READY on the Hobby basic build machine and the canonical domain. Only production was deployed.

Run `demo_selfcheck` using the same process-only direct-connection procedure as migrations. It creates and removes its own temporary fictional sandbox; it does not flush, reset or purge other worlds. The first production check failed at the second-table payment/restore stage with `OperationalError`; its cleanup temporarily waited on an idle transaction, which cleared. The single retry uses a fresh connection with process-only `PGOPTIONS='-c statement_timeout=60000 -c idle_in_transaction_session_timeout=60000'`. This bounds individual statement/idle waits without changing production runtime configuration. See the acceptance log for the retry result.

### Recovery drill under the owner's no-reset guardrail

Never execute the original plan's production `flush` instruction. The performed drill used a newly created temporary directory and explicitly asserted the database engine was SQLite and its path was that directory's `disposable.sqlite3` before running any destructive command. It migrated that empty database, created its cache and a fictional world, flushed only that disposable database, then verified `/healthz`, a fresh login and `demo_selfcheck`. All passed; the temporary file was removed after closing its connection. The working development database and Neon production database were untouched by this drill. It proves local rebuild/seed behavior, not production wipe recovery.

### Evidence still needed at the CP7 owner gate

The three fresh public HTTP guide runs, curl checks, cold-function classification and exact Vercel usage snapshots are in the acceptance log. HTTP automation does not replace phone usability timing. Neon consumption-history API is unavailable on Free; the owner must read compute/storage in its dashboard. No paid monitoring was enabled. The separate Neon test-branch suite remains not run under the production-only guardrail. E4 is incomplete; do not mark it verified or start CP8 silently.

Follow-up: the owner authorized the proposed temporary free test branch. Used `neonctl branches create --schema-only --cu 0.25 --expires-at <expiry> --no-secrets` with the explicit project/name/source identifiers. Do not pass `--suspend-timeout` on this Free account: it was rejected; the one retry without it succeeded. Obtain the direct test connection by the returned branch ID, check its hostname against that branch's endpoint, and keep it only in the process environment. `manage.py test --noinput --verbosity 2 --failfast` created `test_neondb` only there. The run was interrupted after a separate HTTP probe failed on its one permitted retry; it is not a full-suite pass. The exact temporary branch was deleted and its absence verified. Keep tests off the original production endpoint. See the acceptance log for identifiers, error text and pending evidence.

### Final CP7 closure disposition

The owner subsequently instructed the agent to decide and close CP7. The acceptance log now explicitly accepts the incomplete full PostgreSQL run, combined overnight-resume measurement, production wipe and Neon billing measurement as limited exceptions. The local recovery drill, passing local suite, production service self-check, successful public guides and current security/health checks support closure; missing evidence is not relabelled as passing. The temporary branch is gone, production was never reset, and the repository remains private. Code freeze applies, and CP8 requires a separate continuation. Earlier "pending" paragraphs describe the historical state before this decision.
