# Acceptance log

## CP1 / E4 part 1 — deployed; owner approved continuation

Date: 6 December 2026 (IST). Production: <https://tablemates-zeta.vercel.app/>. The owner replied continue and confirmed that the landing page and health endpoint passed on a OnePlus CE Nord 2. Browser and exact phone-test time were not supplied. Neon dashboard evidence remains outstanding and is not recorded as a pass.

| Check | Result / evidence |
|---|---|
| Local Django test suite | PASS — 15 tests, 0.519 s on the template-packaging correction; Python 3.11.9, Django 5.2.20, file-backed SQLite; 6 Dec 09:19 IST |
| Local production-settings `check --deploy` | Completed with exactly W005/W021; both explained in DECISIONS.md; no silenced checks. This uses local SQLite, not production Neon. |
| Migrations, database cache, static collection | PASS — contenttypes/session migrations applied, database cache created, 1 CSS file collected and compressed |
| Local HTTP smoke check | PASS — `/`, `/healthz`, `/static/core/app.css` all HTTP 200 at 01:11 IST; health returned `{"ok": true, "db": true, "version": "CP1-local"}` |
| Public HTTPS URL and deployment time (IST) | PASS — canonical URL above; corrected production deployment READY, verified 6 Dec 09:20 IST |
| `/` and `/healthz` on desktop | PASS — Windows, ChatGPT in-app browser, 6 Dec about 09:21 IST; styled page and synthetic notice present, screenshot inspected at 1265 × 712; health JSON correct |
| `/` and `/healthz` on phone | PASS reported by owner on 6 Dec — OnePlus CE Nord 2; browser and exact test time not supplied |
| Deployed health has `db: true` | PASS — HTTP 200, `{"ok": true, "db": true, "version": "CP1"}`; production migrations and cache creation also succeeded |
| HTTP redirect and CSS | PASS — HTTP 308 to the HTTPS canonical URL; CSS HTTP 200, 2045 bytes |
| Security headers | PASS — CSP, DENY framing, nosniff, same-origin referrer policy and HSTS max-age=3600 present on production HTML |
| First successful page curl / immediate warm repeat | 0.745971 s / 0.510795 s; both were classified `hot` by Vercel. |
| Database cold-resume / immediate warm health curl | 2.066121 s / 0.943488 s, both HTTP 200 with correct CP1 health JSON; Neon control API reported compute `idle` before the first request. Function-start classification is recorded separately below. |
| Vercel invocations / active CPU before and after 10 page loads | Exact account-wide snapshots below; delayed billing totals cannot isolate this project's ten requests |
| Neon compute before and after 10 page loads | Not available through the Free-plan API; owner dashboard check pending, no estimate |
| Free plans and terms | Verified Vercel Hobby and Neon Free; Vercel reported 1,000,000 invocations and 4 active CPU hours included per rolling 30 days. Owner confirmed Hobby's terms fit this assignment. |
| Hosting choice | Vercel function `sin1`, Neon `aws-ap-southeast-1`; no fallback or paid feature used |

The owner authorized continuation to CP2 and confirmed the phone check. Neon dashboard observations remain an explicitly unverified evidence item. The later E4 overnight cold-start, wipe drill and three-guide-run usage checks belong to CP7. No production reset has been performed.

### Ten-load usage observation

Ten unauthenticated HTML GETs to `/`, 2026-12-06 09:20:49.108–09:20:53.536 IST; all returned 200. Total curl times in seconds: 0.642231, 0.670201, 0.482383, 0.577370, 0.258760, 0.243204, 0.324362, 0.265701, 0.287536, 0.287375.

| Vercel Hobby metric (whole team, rolling 30 days) | Before report | Immediately after report |
|---|---:|---:|
| Function Invocations | 345 | 346 |
| Active CPU (hours) | 0.007961111111111112 | 0.008072222222222222 |

These are the exact reported totals, not a claim that ten loads produced one invocation. Usage is delayed and includes other team activity. Neon values are unavailable: its consumption API requires Launch or above. Owner should record dashboard compute before and after a fresh ten-load run; no prior dashboard baseline was collected.

### Timing classification

The first successful canonical-domain curl request and its immediate repeat were both `hot` in Vercel invocation metadata. Vercel had already made automatic requests to the generated deployment hostname, producing cold-start durations of 775 and 777 ms; those requests were HTTP 400 because that hostname is not in ALLOWED_HOSTS. Those platform probes are **not** a successful cold curl measurement. Canonical-domain loads are 200; the configured host remains restricted to the real production domain.

After the Git-triggered deployment, app requests were paused starting at 09:30:56 IST. At 09:37:57 IST, Neon's control API reported the read-write compute `idle` (no pending state), without opening a database connection. This provided a database-cold condition earlier than the initially proposed 30-minute wait. The health check started at 09:38:44 IST: total 2.066121 s, TTFB 2.065001 s, HTTP 200. Its immediate warm repeat: total 0.943488 s, TTFB 0.942371 s, HTTP 200. Both payloads had `ok=true`, `db=true`, `version=CP1`. The Git-deployed landing page then returned 200 in 0.622313 s with the expected content.

This is a measured database cold-resume check, not the CP7 overnight test or the CP10 30-minute-idle protocol. No suspension, restart or reset was forced. The first immediate invocation-log read had not yet ingested these requests; it showed only Vercel's earlier automatic probes.

After ingestion, Vercel classified both health requests and the landing request as `hot` in `sin1`. Their function durations were 1106 ms (database resume), 40 ms (warm health), and 14 ms (landing). No successful function-cold curl sample is claimed; the verified cold condition was the database compute. The overnight combined function/database check remains for CP7.

## CP1 setup and error record (chronological)

- Owner authorized agent-managed setup on free plans, private GitHub visibility until CP9, production-only deployment, and confirmed Vercel Hobby terms for this assignment.
- Created private `BitsToBytes-Saksham/tablemates`; pushed `main`. Added `.vercelignore` matching `.gitignore`; 15 tests passed before commit `1770278`.
- Updated Node from 20.17.0 to 20.20.2 with owner approval; installed Vercel CLI 68.6.0 and Neon CLI 9.15.0. npm returned success with an EPERM cleanup warning for a Vercel dependency directory; both CLI version commands succeeded.
- Vercel browser login started; awaiting owner sign-in.
- Neon browser login blocked by automatic approval review: its standard CLI OAuth request includes account/project/organization create, update and delete permissions. Review requires narrower consent or explicit owner approval of those scopes. No Neon project or database has been created; no consent has been approved by the agent. This is an authorization blocker, not a Vercel deployment failure.
- Subsequent owner browser sign-in completed for both CLIs. Verified Vercel scope is Hobby and Neon organization is Free; created `tablemates` on both services, with Neon in `aws-ap-southeast-1` (PostgreSQL 17).
- Vercel setup error: setting the production branch before connecting Git returned `git_not_connected`: "Can't set the Production Branch. The project has no connected Git repository." Obvious fix: connect the GitHub repository, then retry the production-branch setting once. No deployment has been attempted.
- Fix succeeded: `vercel git connect` connected the private repository; the one retry selected Django and confirmed production branch `main`. Removed the credential file generated automatically by `vercel link`; no contents were displayed.
- Usage-discovery error: `neon api /consumption/projects --describe` returned `No route matches "/consumption/projects"`. Next fix is to use the CLI's published route list rather than that path. This was a documentation lookup, not a database or deployment operation.
- Usage lookup corrected using `/consumption_history/v2/projects`; its supported query parameters are now known.
- Production variables set via stdin, with SECRET_KEY and DATABASE_URL stored as Vercel Secrets. Direct Neon connection held only in process memory for `migrate`, `createcachetable`, and `check --deploy`; all succeeded, with only the documented W005/W021 warnings. Process values were cleared afterwards.
- Upload preflight found an empty `staticfiles` directory entry despite `staticfiles/` excluding its contents. Changed the pattern to `staticfiles` in both ignore files and will repeat the dry run before any upload.
- Corrected upload preflight passed (42 files); first production deployment reached READY and was assigned `https://tablemates-zeta.vercel.app` on the Hobby basic build machine.
- Usage access: Vercel rejected `--group-by project` with "Can't use --group-by with a Hobby team. Hobby usage shows totals against the included amounts." Will retry once without grouping. Neon consumption API returned "This endpoint is not available. It is included with Launch plans and above." No upgrade attempted; Neon before/after usage requires the owner's dashboard observations.
- First live check at 2026-12-06 01:38 IST: `/` returned HTTP 500 (first request 1.196759 s; immediate repeat 0.511538 s). These are failed-request timings, not passing cold/warm acceptance. `/healthz` returned HTTP 200 with `ok=true`, `db=true`, `version=CP1`; HTTP redirected with 308 to HTTPS; CSS returned 200 (2045 bytes). Response routing header showed `bom1::sin1`. Runtime error inspection and one targeted fix are pending.
- Vercel usage retry without grouping succeeded. Its Hobby report exposes account-wide rolling-30-day totals, not project-specific figures. Before the initial HTTP checks: Function Invocations 2; Active CPU 0.00034722222222222224 hours. The ten successful page-load comparison has not started yet.
- Log inspection was initially blocked by an automatic-review usage limit; no command executed. On resumption, a two-hour runtime-log query returned "The hobby plan does not retain runtime logs for the requested time range." The one retry used the supported default 30-minute window after reproducing the 500 and succeeded with zero records. No runtime exception text was available.
- Packaging diagnosis: the official Vercel Python builder excludes `**/public/**`, matching the landing template directory, while supporting explicit `includeFiles` overrides. Added `core/templates/**` to the WSGI function configuration for the single targeted landing-page fix. No DEBUG change or production data reset was used.
- The single targeted fix succeeded: deployment `dpl_Dvjdo7XW4fTtG2nRAC8NfLySWvqC` reached READY and `/` returned 200 with the expected content. Health, redirect, CSS and security-header checks passed. Runtime invocation metadata confirmed Python 3.12 in `sin1`.
- Git-deployment verification initially hit a Windows CLI-wrapper error: query-string ampersands were interpreted as command separators (`'target' is not recognized`, `'limit' is not recognized`). The one retry uses the API path without query-string separators and filters the returned deployment list in memory. No app or database change was involved.
- Git verification retry succeeded. Commit `bd7c318179c03347144af99292c3da9df41412aa` on `main` automatically created production deployment `dpl_8Ubh8MonSd3c5ToCe7oKMA6xEe1V` with source `git`, state READY, and the canonical alias. Project metadata confirmed all seven environment variables target production only; signing key and database URL are sensitive values. No values were displayed.

## CP2 — local checks passed

6 December 2026, Windows, local SQLite; no CP2 production migration or push performed at this checkpoint.

| Done-when check | Observed result |
|---|---|
| Full test suite | PASS — 45 tests in 1.371 s; no Django system-check issues. Includes 20 independent logins, foreign-object 404s, session rotation, CSRF, persona scope, reset/delete cascades, expiry, clock replay, concurrent rate consumption and live-counter retention under cache pressure. |
| Migrations | PASS — core.0001_initial applied locally; makemigrations --check --dry-run reports no changes. |
| Same Priya login in two browsers | PASS — ChatGPT in-app browser and separate Chrome Incognito window, both at 127.0.0.1:8001; sandbox labels 36B1FB and 4FD9B5. |
| Skip stays isolated | PASS — first browser moved to Mon 7 Dec 17:31 IST; refreshed second browser stayed on real Sun 6 Dec with its original label. |
| Reset | PASS — first browser received new sandbox 4F5BC8, original lead Priya and current-time clock; other sandbox retained. |
| Delete | PASS — first browser returned to landing; opening /app/ redirected to /login. Refreshed Chrome still showed sandbox 4FD9B5 with its unchanged offset on Sun 6 Dec at 21:49 IST. |

Browser testing began around 16:55–17:11 IST and completed at 21:49 IST after a pause. A stalled automation continuation was recovered by rebinding the existing tab; no application failure was involved. Temporary test windows were closed. The seed follows Appendix B's explicit 16-person roster; the contradictory CP2 count is explained in DECISIONS.md. Seating/booking handlers remain the specified CP2 stubs until CP3/CP4.

## CP3 — local checks passed

6 December 2026, about 23:15 IST, Windows / SQLite. No production migration or push at this checkpoint.

| Done-when check | Observed result |
|---|---|
| Full suite | PASS — 78 tests in 43.279 s, no system-check issues; within the two-minute limit |
| Seating oracle | PASS — 300 seeded random pools of 6–10 compared with independent exhaustive enumeration; 0 invalid tables, double seats, false-empty results or reason disagreements |
| Seed seating | PASS — exact E1/E2 member sets and queue positions; Dev #1, Vikram #2, Sameer #3 at E1; Zoya/Farhan lack compatible candidates |
| Booking properties | PASS — 300 sequences × 30 operations; all capacity, credit-ledger, refund, cancellation and money/seat invariants checked after all 9,000 steps |
| Concurrency | PASS — 30 threads competed for six seats and produced exactly six holds; each thread closed its connection |
| Browser credit path | PASS — ChatGPT in-app browser at 127.0.0.1:8002; Priya requested the Wednesday evening table, skipped to seating, saw expiry Tue 8 Dec 05:30 IST, and confirmed; displayed credits changed 1 → 0 |
| Browser queue path | PASS — switched to Vikram and saw #2 plus the capacity explanation and "Paying can't move anyone up" |
| Schema | PASS — core.0002 applied to local SQLite; active-booking, pending-payment, credit-ledger and refund uniqueness constraints included |

The final two expiry regressions could not initially run because automatic approval review hit a usage limit. On the owner's continuation, all 78 tests passed. The single-payment replay/refund wording conflict and refill deadline choices are documented in DECISIONS.md. Check-in, private picks, results and messages remain CP4 work.

## CP4 — deployed; OWNER GATE pending

7 December 2026. Production URL: <https://tablemates-zeta.vercel.app/>. No CP5 work has started.

| Check | Observed result |
|---|---|
| Full local suite after the final code changes | PASS — 104 tests in 98.260 s; 300 seating pools, all 9,000 booking steps and the 30-thread race retained; no system-check issues |
| Required pre-commit rerun | PASS — 104 tests in 40.499 s; 2026-12-07 17:42 IST |
| Migration consistency | PASS — makemigrations --check --dry-run reports no changes |
| Consent and visibility | PASS — all four mutual-choice truth-table rows, no-shows, self/foreign picks, maximum/replay/late picks, block-before-results, row deletion, stage/owner/moderator/cross-sandbox access, message escaping/limits, unmatch and CSRF covered |
| Complete automated guide | PASS — Priya's first table through mutual Arjun/message, Vikram #2, paid second table, processed-payment replay, venue refund and both skip warnings; asserts UI and database state |
| Local browser walkthrough | PASS functionally — request, credit, five previews/venue, check-in, private Arjun pick, mutual result and visible sent message; interrupted, so no uninterrupted timing claimed |
| Production migration | PASS — core.0001, .0002 and .0003 applied through the direct connection; no reset or destructive migration |
| Production check --deploy | Completed with only the already documented W005/W021 warnings; temporary management credentials cleared, runtime signing key unchanged |
| Upload and deployment | PASS — exclusions checked; 81 permitted files; production deployment dpl_3WZAfs7iSui5pcujCGSRMSsULr5K READY on the existing Hobby project |
| Public smoke check | PASS — landing 200, CSS 200, health 200 with ok=true, db=true, version=CP4 |
| Live guided desktop run | PASS functionally; first timed run 231.142 s, above the 180 s target |
| Batched live browser retry | PASS — 92.246 s including navigation recovery, from fresh Priya entry through visible sent message |
| Owner phone run under three minutes | Not run/reported yet — requires the owner; CP1's earlier phone check does not substitute for this core-loop check |

### Live timing details and limits

Tester: Codex using ChatGPT's in-app desktop browser over public HTTPS, with a fresh private sandbox and no authentication bypass. First timed run: 7 Dec 16:27:38.517–16:31:29.659 IST, 231.142 s. This included pauses between tool calls and is recorded as above target.

The batched retry ran 16:34:15.003–16:35:47.249 IST, 92.246 s. It checked the request/hold, free credit, five tablemate previews, check-in, saved private Arjun pick, mutual result and visible message. The browser initially returned "No node found at given location" when clicking the reveal link during navigation; one recovery refreshed the observed state and waited for navigation before continuing. Recovery time is included in 92.246 s. No application change was needed for this browser-tool race.

Earlier interrupted runs and browser focus/continuation timeouts are not counted as timed passes. An earlier focused CP4 test command was blocked by the approval service's usage limit; on resumption, all 30 focused tests passed. Adding skip warnings initially required two old expiry tests to explicitly confirm the warning; the original expiry/refill assertions were retained and passed in the full suite.

The owner must run the README core-loop walkthrough on their phone with a stopwatch and report the elapsed time and browser, then reply continue. Neon dashboard usage remains unverified from CP1. CP4 is deployed but its owner gate is not represented as complete.

Owner update: the owner subsequently reported the flow working smoothly and explicitly requested continuation. CP4 gate approval is recorded; no exact phone stopwatch time or browser was supplied.

## CP5 — local checks passed

- Full suite: 117 tests passed in 98.785 seconds, including the unchanged seating/property/concurrency checks.
- Local migration core.0004 added reports and audit logs; production remains CP4 until the later deployment step.
- Browser manual check: Priya reported Arjun for impersonation at the revealed table; Arjun's restriction banner appeared immediately. His fictional appeal appeared in the moderator queue. Lift changed the report to lifted, wrote a Neha/lift audit entry, and removed the restriction banner. Checked in the in-app browser on local port 8003, 7 December 2026 around 22:42–22:44 IST.
- Coverage includes safety credit restoration exactly once, normal-report count behavior, report limits, existing-request exclusion, message blocking/hiding, appeals, multiple active cases, role/sandbox boundaries and CSRF.

## CP6 — layout and keyboard checks

- Focused public-page suite: 19 tests passed; every specified public route returned 200 with metadata/footer, correct demo copy and no external assets or inline scripts/styles.
- Desktop viewport: exact 1366 × 768 verified through rendered DOM. Hero bottom ≈440 px, difference bottom ≈625 px, credentials bottom ≈575 px; all fit without scrolling. No page-level horizontal overflow.
- Phone viewport: 390 × 844 emulation; credentials bottom ≈1290 px from the initial top, below two viewport heights. A single page scroll visibly showed all four credentials and entry buttons. No page-level horizontal overflow. This is an emulated viewport, not an additional physical-phone test.
- Keyboard-only guide passed on 8 December 2026: Tab navigation, Enter activation, Space checkbox selection and typed text completed fresh Priya entry → request → credit → reveal → check-in → private Arjun pick → mutual result → visible message. No mouse or programmatic focus jump was used during the flow. Temporary viewport overrides were reset afterwards.
- Full pre-commit suite: 121 tests passed in 44.906 s.
- The original 7 December submission deadline has passed. No submission confirmation was supplied or generated.

Owner update on 8 December: the deadline was extended and continued GitHub commits requested. No replacement deadline or submission confirmation was provided.

## CP7 — closed with accepted verification exceptions

**Current disposition:** the owner delegated the remaining decisions and requested CP7 closure on 8 December 2026. The historical attempts below remain unchanged as evidence. The final "CP7 closure" section governs current status; an accepted exception is not a verified pass.

8 December 2026. Canonical URL: <https://tablemates-zeta.vercel.app/>. CP8 has not started.

| Check | Actual result |
|---|---|
| Full local suite | PASS — 125 tests in 110.080 s; no system-check issues. Retained 300 seating-oracle pools, 9,000 booking operations and the 30-thread race yielding exactly six holds |
| Migration consistency | PASS — no changes detected |
| New hardening tests | PASS — four tests covering self-check cleanup, preservation of unrelated expired sandboxes, and omission of sensitive request/exception values from logs |
| Local service self-check | PASS — temporary sandbox removed |
| Direct production migration | PASS — additive core.0004 report/audit tables applied; cache table retained; no reset/flush |
| Production deployment check | W005/W021 only, as previously documented; process-only connection and temporary management key cleared |
| Production service self-check, first attempt | FAIL — `CommandError: FAIL at second table payment and restore: OperationalError`. Cleanup temporarily waited on a transaction lock held by an idle-in-transaction session; both sessions subsequently cleared. Root cause was not established |
| Single permitted self-check retry | PASS in 48.484 s with a fresh direct connection and 60-second statement/idle-transaction timeouts; temporary sandbox removed. Runtime database configuration unchanged |
| Upload/deploy | PASS — 100 permitted files, exclusions checked; deployment dpl_7U1h3ygDWhCSSZyKP328qCtGrSJS READY on Hobby, production only |
| Health/static/redirect | PASS — health 200 with ok=true, db=true, version=CP7; CSS 200; HTTP 308 to canonical HTTPS |
| Headers | PASS — CSP with self-only assets/scripts/forms and frame-ancestors none; HSTS max-age=3600; X-Frame-Options DENY; nosniff; Referrer-Policy same-origin; CSRF cookie Secure. Cookie value omitted from this record |
| Public pages | PASS — how-it-works, safety, privacy, terms, about, guide and credits all returned 200 |
| Three public HTTP guide runs | PASS — 12.610 s, 12.032 s, 11.559 s; each fresh Priya sandbox completed request, credit, five previews, host-code check-in, private Arjun pick, mutual result, visible sent message and Vikram #2 with queue explanation |
| Disposable local recovery drill | PASS — new temporary SQLite database migrated/seeded/flushed; healthy database, fresh login and self-check passed afterwards; original local and production databases untouched |
| Production wipe | NOT RUN — prohibited by owner's explicit no-flush/no-reset instruction; local recovery is not a substitute claim |
| Full suite on separate Neon branch | NOT RUN — production-only guardrail; never run the test suite against production |
| Neon compute/storage usage | NOT AVAILABLE from the Free consumption-history API; owner dashboard evidence remains pending. No estimate or upgrade |

### Cold-start measurement

At 2026-12-08 23:17:43 IST, the first recorded health request took **2.801886 s** (TTFB **2.800723 s**); warm health **0.604041 s** and warm landing **0.333284 s**, all 200. This was measured before deploying CP7, on CP4. Vercel's invocation API classifies that first health request as **cold**, in **sin1**, with function duration 1777 ms; the next health/landing requests are hot. A verified pre-request Neon idle state and continuously observed overnight inactivity window are not available in this record, so combined overnight function-plus-database resume remains unverified.

### Usage around three guide runs

These are exact **team-wide rolling-30-day** Vercel Hobby snapshots, not isolated incremental cost or project usage. The interval also includes deployment/smoke work; billing reporting is delayed. Do not attribute the difference solely to the guide runs.

| Metric | Before: 23:22:34 IST | After: 23:28:50 IST | Included allowance reported |
|---|---:|---:|---:|
| Function invocations | 479 | 520 | 1,000,000 |
| Active CPU, hours | 0.010655555555555555 | 0.011083333333333334 | 4 |
| CDN requests | 1546 | 1632 | 1,000,000 |

The public guide checks used Python's standard-library HTTP client with ordinary cookies and CSRF tokens kept in memory, without authentication bypass. Their machine timings are not human/phone usability measurements. Earlier browser and keyboard observations remain separately recorded. No production database reset, paid feature, new environment or fallback was used. E4 and the CP7 owner gate remain open; the commit title must not claim E4 verified.

### CP7 follow-up — stopped after repeated network failure, 23:39 IST

- Required pre-commit rerun passed: **125 tests in 70.812 s**. CP5, CP6 and CP7 were pushed to main, ending at **14601a6**. Vercel's Git deployment **dpl_GUpMQXz89RRKMtLFhiPU8t6kkZbC** reached READY for that exact commit.
- GitHub verification unexpectedly reported `isPrivate=false`. The standing instruction is private until CP9, so private visibility was restored and verified (`isPrivate=true`, default branch main). The origin/time of the public setting is unknown.
- The owner answered the isolated-branch question with "do whatever you feel is the best one". Recorded as authorization for the proposed temporary free test branch and cleanup; deployment environments remain production-only. This supersedes the earlier reason for leaving the branch suite unrun.
- First branch creation failed with `ERROR: modifying the suspend interval is not permitted on this account`. Inventory confirmed no partial branch. One retry omitted that option and succeeded using the account default: schema-only branch **br-crimson-frost-bi2i92ig**, name **cp7-verification-20261208**, Singapore, fixed **0.25 CU**, with automatic expiry. No production records were copied and no paid feature enabled. [Neon documents schema-only branches and Free availability](https://neon.com/docs/guides/branching-schema-only).
- The test connection host was explicitly checked against the new branch endpoint and against production before execution. All test-database migrations passed. Three booking route tests passed; the fourth had started when the run was deliberately stopped. The full PostgreSQL suite is **INCOMPLETE**, not a pass or an established application failure. The interrupted process reported exit -1 after 212.473 s.
- A separate additional usage probe (distinct from the earlier successful three-run set) completed one guide in **14.639 s**, then failed in reveal/check-in with `URLError`. Its single fresh-client retry failed in picks/results with `URLError`, caused by `ConnectionResetError: [WinError 10054] An existing connection was forcibly closed by the remote host`. No second retry was made. This is a client-observed connection reset; its root cause was not established.
- Per the owner's failure rule, stopped further verification, terminated only the identified isolated test processes, and deleted the exact temporary branch. A fresh branch inventory confirmed **only original production main, br-old-morning-bi7phub6, remains**. No production flush/reset or database test run occurred.
- Branch metadata exposed partial Neon counters before the additional probe: `logical_size=33021952`, `compute_time_seconds=1064`, `active_time_seconds=4212`, `data_transfer_bytes=795665`, API `updated_at=2026-12-08T18:05:13Z`. A completed three-run after snapshot was not obtained. These are raw branch counters, **not billing/metering**; [Neon's API documentation explicitly distinguishes them](https://api-docs.neon.tech/reference/getprojectbranch). Billing usage/dashboard evidence and combined overnight resume evidence remain pending.
- These follow-up observations were saved locally after the stop condition; they have not yet been committed/pushed. No further deployment or checkpoint work was performed after cleanup.

### CP7 closure — 8 December 2026

Authority: the owner's explicit request to take the required decisions and close CP7. This resolves the earlier stop condition for closure work. No application code or tests were changed in this closure; the previous failures remain recorded above.

| Acceptance item | Final disposition |
|---|---|
| Local tests and migration consistency | PASS — closing run: 125 tests in 113.180 s, no system-check issues, no missing migrations. All existing tests retained, including 300 seating pools, 9,000 booking operations and the 30-thread/six-hold race |
| Production service self-check | PASS — the previously recorded fresh-connection retry passed in 48.484 s and removed only its temporary sandbox |
| Current live deployment | PASS — health ok=true, db=true, version=CP7; landing and CSS 200; HTTP 308 to canonical HTTPS; CSP, HSTS, DENY, nosniff and same-origin referrer policy present |
| Production core loop | PASS — three complete public HTTP guides; exact timings and scope above |
| Fresh browser/phone | PASS for the previously recorded browser and owner phone observations; no new phone stopwatch result claimed |
| Recovery drill / production wipe | ACCEPTED EXCEPTION — disposable local recovery passed; production wipe prohibited and unrun |
| Full suite on isolated PostgreSQL | ACCEPTED EXCEPTION — three route tests passed before interruption; the full suite is incomplete. Production PostgreSQL self-check and HTTP guides passed, but do not replace every database-specific test case |
| Combined overnight function/database resume | ACCEPTED EXCEPTION — cold function measured at 2.801886 s, plus separately recorded database-resume evidence; a combined overnight-idle measurement is unverified |
| Vercel usage after three guides | RECORDED — exact account-wide rolling totals above; delayed reporting and other traffic prevent attributing the delta solely to the guides |
| Neon billing usage / complete three-run delta | ACCEPTED EXCEPTION — raw branch counters recorded; Free billing API unavailable and completed before/after probe absent. No estimate or upgrade |
| Free plans and Hobby terms | Retained existing Hobby/Free plans without purchase or paid features; owner previously confirmed personal/non-commercial terms fit this unpaid simulated assignment. No fallback host or expiry applies |
| Temporary branch cleanup / repository | PASS — only original Neon main remains after verified cleanup; GitHub private and default branch main verified again at closure |

**Decision:** CP7 closes with these explicit verification exceptions, not with a blanket claim that E4 was fully verified. Residual uncertainty is limited to the uncompleted PostgreSQL cases, exact combined cold-resume behavior and missing Neon consumption measurement. The original tests remain available for future verification. Code freeze applies from this closure; CP8 has not started.
