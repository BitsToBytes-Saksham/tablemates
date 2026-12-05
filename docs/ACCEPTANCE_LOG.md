# Acceptance log

## CP1 / E4 part 1 — pending owner deployment

Date: 6 December 2026. No deployed pass is claimed.

| Check | Result / evidence |
|---|---|
| Local Django test suite | PASS — 15 tests, 0.532 s; Python 3.11.9, Django 5.2.20, file-backed SQLite; 6 Dec 01:10 IST |
| Local production-settings `check --deploy` | Completed with exactly W005/W021; both explained in DECISIONS.md; no silenced checks. This uses local SQLite, not production Neon. |
| Migrations, database cache, static collection | PASS — contenttypes/session migrations applied, database cache created, 1 CSS file collected and compressed |
| Local HTTP smoke check | PASS — `/`, `/healthz`, `/static/core/app.css` all HTTP 200 at 01:11 IST; health returned `{"ok": true, "db": true, "version": "CP1-local"}` |
| Public HTTPS URL and deployment time (IST) | Not run — owner creates accounts/remote and deploys |
| `/` and `/healthz` on laptop | Not run — record device, browser, time and result |
| `/` and `/healthz` on phone | Not run — record device, browser, time and result |
| Deployed health has `db: true` | Not run — no production database supplied |
| First-load time | Not measured |
| Vercel invocations / active CPU before and after 10 page loads | Not measured |
| Neon compute before and after 10 page loads | Not measured |
| Current free plan limits and owner assessment of Hobby terms | Pending owner review |
| Hosting choice | Vercel/Neon approved in §1; live feasibility remains unverified |

CP1 remains open. The owner must supply the deployment observations and reply **continue** before CP2. The later E4 overnight cold-start, wipe drill and three-guide-run usage checks belong to CP7.
