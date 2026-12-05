# Decisions

## Owner-approved record

The owner explicitly confirmed `IMPLEMENTATION.md` §1 as written on 6 December 2026: D2-lite, the stated scope, Vercel Hobby with Neon (PythonAnywhere fallback), synthetic-only demonstration, and the policy table. The [product thesis](foundation/PRODUCT_THESIS.md) contains the rationale. Do not treat planned acceptance work as completed evidence.

## Build-time decisions

- **CP0 source:** use the most recently attached `codex_starter (1).zip`. Its root plan matches `IMPLEMENTATION (2).md` byte for byte (SHA-256 `F28210FF8073B91AE2CE346E50351BCA01CE71AF183AFAD312E37CD1892D1DE3`). `IMPLEMENTATION (1).md` differs and was retained in Downloads. The duplicate `(2)` download is outside the requested cleanup.
- **CP0 scope:** the user's request limits setup to a local repository and reserves accounts and the remote repository to the owner, overriding the account-creation steps in the attachment. CP0 precedes `manage.py`, so no application tests could run for that foundation commit. `main` follows the plan's production-only branch rule.
- **Python:** use installed Python 3.11.9 locally (within the permitted range) and retain `.python-version` 3.12 for deployment. Store Python needs execution outside the Codex sandbox. No Python installation or system PATH change was made.
- **Environment files:** `.env.local` overrides `.env`, while existing process variables take precedence. Accept literal values only; no expansion. Missing/placeholder `SECRET_KEY` fails startup. Secrets are generated locally into ignored files and never committed.
- **Database:** the supplied plan permits SQLite for local use and the PythonAnywhere fallback. On Vercel (`VERCEL=1`), fail startup without `DATABASE_URL` rather than silently use ephemeral SQLite. PostgreSQL URLs require SSL and `conn_max_age=0` as specified. Use a file-backed SQLite test database.
- **Security:** retain the specified HSTS duration of 3600 seconds in production. `security.W005` (include subdomains) and `security.W021` (preload) are intentionally left visible: this temporary demo does not commit its subdomains to HTTPS or request browser preload enrollment. All other deployment-check warnings must be fixed. See [Django 5.2 checks](https://docs.djangoproject.com/en/5.2/ref/checks/#security) and [HSTS settings](https://docs.djangoproject.com/en/5.2/ref/settings/#secure-hsts-preload). No checks are silenced.
- **Static assets:** use WhiteNoise's compressed storage without manifest hashes for the small CP1 CSS file. `STATIC_ROOT` enables Vercel's automatic collection. No `vercel.json`, build script, or additional dependency is needed per [Vercel's Django documentation](https://vercel.com/docs/frameworks/full-stack/django).
- **Scope:** add the approved policy module now because session lifetime depends on it. CP1 landing copy explicitly says login is not available yet; no dead login controls or CP2 functionality are included.
- **Owner gate:** a local CP1 handoff commit can be pushed by the owner for deployment. The final `CP1: walking skeleton deployed` commit and CP2 must wait for the deployed E4 evidence and the owner's `continue`; a local pass does not satisfy the full checkpoint.
