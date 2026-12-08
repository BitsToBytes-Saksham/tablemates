# IMPLEMENTATION.md: Tablemates (working name)

**Build plan for the eLitmus "Reinvent the Dating App" submission. Original build window: 6–7 Dec 2026. On 8 Dec the owner extended the deadline and authorized continued GitHub commits; no replacement deadline was specified.**

This file is the single instruction set for the coding agent (Codex) and the owner (Saksham). It turns the approved product foundation into a working, deployed product in ten checkpoints. Everything Codex needs is in this file. The documents in `docs/foundation/` explain why, and should be opened only to settle a question this file does not answer.

---

## 0. How to use this file

### 0.1 For the owner

1. Read §1 and confirm or edit the three decision lines. Handing this file to Codex records them.
2. Run CP0 (§10) yourself: about 30 minutes.
3. Give Codex this prompt:

   > Read `IMPLEMENTATION.md` at the repository root. Implement it checkpoint by checkpoint, starting at CP1. At the end of each checkpoint, run the commands in its "Done when" list, show me the results, append a factual line to `docs/JOURNEY_NOTES.md`, and commit with the message `CPn: <title>`. Stop after each checkpoint marked **OWNER GATE** until I reply "continue". Do not build anything that is not in this file.

4. At each **OWNER GATE**, do the manual check it lists (5–15 minutes), then reply "continue".

### 0.2 Rules for Codex (always apply)

| # | Rule |
|---|---|
| R1 | Build only what this file specifies. If something is ambiguous, choose the simplest option consistent with §6 and record it in `docs/DECISIONS.md` under "Build-time decisions". |
| R2 | Do not start a checkpoint until the previous one's "Done when" list passes. Never delete or weaken a test to make it pass. |
| R3 | Dependencies are limited to §4.3. Adding any package needs an entry in the README's third-party inventory and a reason in `docs/DECISIONS.md`. |
| R4 | The only network call at runtime is to the app's own database. No CDNs, external fonts, analytics, email, SMS or payment providers. |
| R5 | No secrets in the repository. Configuration comes from environment variables, and `.env.example` lists every variable with a safe placeholder. |
| R6 | Data is synthetic only. Every person, venue, report and payment in the seed is fictional and labelled. Never use a real café's name, or a real person's name or likeness. |
| R7 | Keep the code small and readable, because the owner must explain every part of it in an interview (brief §5.1; generic instruction G-06). Target at most ~2,500 lines of Python excluding tests. Use plain functions and Django views, with a docstring on every service function. No metaprogramming, no class hierarchies for their own sake, no inline JavaScript. |
| R8 | Store times in UTC and show them in IST (Asia/Kolkata). All sandbox logic uses the sandbox clock (§6.3), never `timezone.now()` directly. |
| R9 | Never write the owner's form answers or invent the journey. `docs/JOURNEY_NOTES.md` gets factual build events only: checkpoint, time and test counts. |
| R10 | Policy values live only in `core/policy.py` (§6.0). Do not hard-code them elsewhere. |

---

## 1. Decision record

The owner records these on 6 Dec 2026. Handing this file to Codex confirms them. **If a line is wrong, edit it before handing over.** Nothing here is assumed by silence.

| ID | Decision | Record |
|---|---|---|
| AP-1 | Adopt the D2-lite thesis (`docs/foundation/PRODUCT_THESIS.md` v0.2): one format (a hosted café table of six); date-only, consent-first picks; the seating rule with honest limits on inclusion; the eLitmus channel kept as a written hypothesis only | **Accepted**, 6 Dec 2026. Reason: retained after independent review; the most robust option |
| AP-2 | Build window and scope | **Modified**, 6 Dec 2026: build on 6–7 Dec using an AI coding agent; scope cut to this file's must-list; submit on 7 Dec. The architecture baseline in §4 is approved when E4 passes at CP1 and CP7. **Host: Vercel (Hobby) with Neon free Postgres**, chosen by the owner on 6 Dec; PythonAnywhere is the fallback (§12) |
| AP-3 | The public demo is synthetic-only: published demo logins; a new private sandbox per login; a simulated, labelled checkout and verification badge; no real sign-up, email, payment or venue | **Accepted**, 6 Dec 2026 |

**Preserved decisions (do not change):**

- The owner is Saksham.
- The original 7 Dec 2026 deadline was extended by the owner on 8 Dec; a new date has not been specified.
- There are no user interviews before submission.
- No money is spent: free tools and hosting only.

**Policy record (the closure patch).** These values close the remaining policy questions. They are the only values the build uses (§6.0). To change one, edit `core/policy.py` and this table together.

| ID | Policy | Value |
|---|---|---|
| P1 | Seating runs | 48 h before the table starts |
| P2 | Seat offer (hold) | 12 h to confirm. Unconfirmed holds expire and the seat is refilled from the waitlist |
| P3 | Reveal of tablemates and venue, and end of free cancellation | 24 h before the start; both happen at the same moment |
| P4 | Table length; pick window | 90 minutes; picks close 24 h after the end |
| P5 | Picks | At most 2 "See again" picks per table. They are private. A match is created only if the pick is mutual, at window close. One-sided picks are deleted at window close |
| P6 | Price | First table free (1 credit). Then ₹299 per seat, GST included (assumed 18%). The seat fee only: food and drinks are bought at the venue |
| P7 | Cancellation | Free (credit restored, or refund simulated) until P3. After P3, or on a no-show, nothing is restored. A platform cancellation restores everything. Safety exception: blocking a tablemate after the reveal releases your seat at no cost |
| P8 | Late or duplicate payment success | Never creates a seat. Refunded exactly once (simulated) |
| P9 | Seating hard constraints | H1–H4 in §6.4. Queue by longest wait; stable hash tie-break; no paid or referral priority; no guarantee |
| P10 | Previews | First name, age band, one chosen line and intent. Shown only to confirmed tablemates, from the reveal until window close |
| P11 | Reports | High-severity categories trigger an immediate interim restriction pending human review, with appeal. A count of reports alone never triggers anything |
| P12 | Demo sandbox expiry | 7 days without use; deleted on "Delete this sandbox" |
| P13 | Messages | Text only, at most 500 characters, between matches only. No group chat, no contact before a match |
| P14 | Safety copy | Emergency number 112. "A person reviews every report (target at launch: within 24 hours). In this demo, the moderator persona plays that role." There is never a 24/7 claim |

---

## 2. What we are building

**One paragraph (reuse it in the README).** Tablemates is a dating product for early-career professionals that replaces swiping with a seat at a small hosted table of six at a public café. Seats go through a transparent queue that money cannot jump. After the table, each person privately marks up to two tablemates they would like to see again. **Nothing is shown to anyone unless the interest is mutual**: there is no rejection signal, no group chat, and no contact without a mutual pick. Matches can then message. The first table is free, and after that a seat costs ₹299.

**The live demo** is a synthetic world. Every evaluator who logs in gets a private sandbox with fictional members, venues and a clock they can skip forward. In three minutes they can request a seat, be seated, see the table, check in, pick privately, get a mutual match and send a message. They can switch to another persona to see the other side, the waitlist or the moderator queue.

**The core loop:**

request a seat → seating (48 h before) → hold, then confirm (free credit or simulated ₹299) → reveal (24 h before) → check in → private picks (until 24 h after) → results (mutual only) → messages

**Not a clone (brief §2).** There is no feed, no swiping, no profile browsing, no photos and no chat before meeting. Contact requires a mutual choice made after meeting in person.

---

## 3. Brief compliance and deliverables

The original assignment document (`docs/foundation/sources/brief_2026-11-30.md`) is the primary source. Every instruction in it is mapped below to where this plan meets it.

| Brief instruction | How the build meets it | Checked at |
|---|---|---|
| "end-to-end own and develop a dating app" | A complete working loop (§2) plus the business, go-to-market and legal thinking in the app pages and the README | CP4, CP6, CP9 |
| "thinking about getting users to sign up" | The `/about` page and README explain the launch channel (an opt-in invitation, density rule, waitlist). The form answer to Q7 is written by the owner | CP6, CP10 |
| "earning revenue" | The paid seat is visible and usable through a labelled simulated checkout; `/about` covers the business model; the owner answers Q8 | CP3, CP6, CP10 |
| "any other legal implications" | Privacy notice, terms and guidelines, safety centre, grievance route, age rule, no real data, honest labels | CP6 |
| "just do not make another Tinder or Hinge clone" | Meet first; consent-first follow-up; explained queue (§2) | CP4, CP8 (AC-T9) |
| "interested in the reasoning behind your decisions" | README "Why it's built this way"; `docs/DECISIONS.md`; `docs/foundation/` | CP9 |
| "free to choose any technology stack… completely free to use any AI for generating code" | Django, with Postgres (Neon) in production and SQLite locally (§4). Codex generates the code, and the README discloses this | CP1, CP9 |
| "web application, progressive web application or a combination" | A responsive web application | CP6 |
| "must demonstrate a working product rather than just a design or prototype" | Real persistence, rules, tests and deployment. No mock screens | CP7, CP8 |
| "url with some user ids and passwords" | Published synthetic demo logins (§6.1) on the landing page, in the README and next to the hosting link in the form | CP2, CP10 |
| Deliverable 1: live, accessible application | A public HTTPS URL; E4 verified | CP1, CP7, CP8 |
| Deliverable 2: GitHub repository with the complete source and instructions to run | A public repository; the README's run steps checked from a fresh clone | CP9 |
| "The assignment must represent your own original work… make the key decisions" | The decisions are the owner's (§1). The code is newly generated for this project | CP0, CP9 |
| "templates, open-source projects or third-party components… their use must be disclosed" | A third-party inventory in the README and on `/credits`, plus an AI-use statement | CP9 |
| "You are not expected to spend money" | Vercel Hobby and Neon's free plan; no paid service | CP1 |
| Google Form fields 1–10 | §13 submission pack; the owner writes Q7–Q10 | CP10 |
| Generic instructions: "This isn't just a coding exercise"; "evaluated rigorously"; interview on 15 Dec "heavily driven by the assignment" | Tests, acceptance log, decision records, and a code tour for interview preparation | CP7–CP9, §14 |

**Deliverables checklist** (all must be true before CP10):

- [ ] Live URL over HTTPS, opening on a phone and a laptop
- [ ] Demo logins work, each giving a fresh sandbox
- [ ] Public GitHub repository with the complete source, the README run steps and the tests
- [ ] README discloses third-party components and AI use
- [ ] `docs/ACCEPTANCE_LOG.md` filled in (CP8)
- [ ] Form fields 1–10 ready (§13); Q7–Q10 written by the owner

---

## 4. Architecture baseline

### 4.1 Stack and hosting (why)

| Choice | Decision | Why |
|---|---|---|
| Language and framework | Python 3.12 (3.10 or later works), **Django 5.2 LTS** | One deployable unit. Built-in sessions, CSRF protection, template auto-escaping, ORM migrations, transactions and a test runner. Easy to explain line by line |
| UI | Server-rendered Django templates, one hand-written CSS file, at most one small JS file | No build step, no SPA framework, no CDN. Fast to make accessible |
| Database | **Postgres in production** through `DATABASE_URL`: Neon's free plan, added from the Vercel project's Storage tab, so Vercel sets `DATABASE_URL` automatically. Use Neon's pooled connection string. **SQLite locally** for development and tests, whenever `DATABASE_URL` is not set | Vercel functions have no persistent disk, so the database must be external. Neon's free plan is permanent and needs no card. It gives 1 GB of storage and 100 CU-hours a month per project, and suspends after 5 minutes idle, so the first request after a pause is slower |
| Host (primary) | **Vercel Hobby.** Zero-configuration Django support: it detects `manage.py`, runs `collectstatic` when `STATIC_ROOT` is set, and serves static files from its CDN. Every push to `main` deploys automatically. URL: `https://<project>.vercel.app` | The fastest path for a two-day build, with no server to administer. Hobby includes about 1 million function invocations and 4 hours of active CPU a month, far more than evaluators will use. **Terms:** Hobby is for "personal or non-commercial use" (Vercel Terms §4), and the term is not defined there. An unpaid hiring assignment with only simulated payments fits that reading, but it is the owner's judgement (E4 item 7) |
| Host (fallback) | PythonAnywhere free account: SQLite on its persistent disk, one web app, renewed monthly | Use only if E4 fails on Vercel |
| Not used | Render (instances sleep and the filesystem is ephemeral), any paid tier, any external API | — |

### 4.2 How a request flows

1. Middleware sets security headers (§6.12) and, when maintenance is on, returns the maintenance page.
2. For `/app/...` routes, the `sandbox_required` decorator loads `sandbox` and `member` from the session (`session["sandbox_id"]`, `session["member_id"]`). If there is no valid sandbox for the session, it redirects to `/login`. Otherwise it updates `sandbox.last_seen_at`. Looking up any object that belongs to another sandbox, or to another member where §6.10 forbids it, returns **404**.
3. `advance(sandbox)` runs every due milestone idempotently inside one transaction (§6.3): seating, hold expiry and refill, reveal, check-in automation, scripted picks, results.
4. The view calls a service function in `core/services/`. Every query is filtered by `sandbox`, and then by member or role.
5. The template renders. All text is auto-escaped, and no inline scripts are used.

### 4.3 Dependencies (complete list)

| Package | Use |
|---|---|
| `Django>=5.2,<5.3` | Framework |
| `whitenoise>=6.6,<7` | Static files locally and on the fallback host (Vercel serves them from its CDN) |
| `dj-database-url>=2,<3` | Parsing `DATABASE_URL`, including `sslmode` |
| `psycopg[binary]>=3.2,<4` | Postgres driver |

### 4.4 Repository layout

```
tablemates/
├── IMPLEMENTATION.md        AGENTS.md        README.md
├── requirements.txt         .python-version (3.12)        vercel.json (only if needed)        .env.example        .gitignore
├── manage.py
├── tablemates/              settings.py  urls.py  wsgi.py
├── core/
│   ├── policy.py            all policy constants (§6.0)
│   ├── models.py            §5
│   ├── clock.py             sandbox time, milestones, advance()
│   ├── seed.py              the synthetic world (Appendix B)
│   ├── seating.py           pure seating functions (no Django imports), ported from docs/reference/e1_seating_probe.py
│   ├── services/            sandbox.py  seating_service.py  booking.py  picks.py  messaging.py  safety.py
│   ├── views/               public.py  demo.py  member.py  moderation.py
│   ├── middleware.py        security headers, maintenance mode
│   ├── ratelimit.py
│   ├── templates/           base.html, public/*, app/*, errors/*
│   ├── static/core/         app.css  app.js (optional, tiny)
│   ├── management/commands/ purge_sandboxes.py  demo_selfcheck.py
│   └── tests/               §8
└── docs/
    ├── DECISIONS.md   CODE_TOUR.md   DEPLOY.md   ACCEPTANCE_LOG.md   JOURNEY_NOTES.md   SUBMISSION.md
    ├── foundation/    product documents from discovery and the Gate A review
    └── reference/     e1_seating_probe.py  e2_isolation_probe.py  e3_booking_probe.py
```

---

## 5. Data model

All models carry `sandbox` (a foreign key, `on_delete=CASCADE`) except `Sandbox` itself. Objects that appear in URLs use UUID primary keys.

| Model | Fields | Constraints and notes |
|---|---|---|
| `Sandbox` | id (UUID), created_at, last_seen_at, clock_offset_seconds (int, default 0), lead_persona (str), label (6 characters, shown in the UI) | Deleted on "Delete this sandbox", or by the purge after 7 idle days |
| `Member` | key (slug, unique per sandbox), first_name, gender (`W`/`M`/`N`), seeks (comma set of `W`/`M`/`N`), age, age_min, age_max, area, line (at most 120 characters), intent (always "Serious dating"), kind (`persona`/`synthetic`/`moderator`), driven (bool), same_gender_ok (bool), joined_at, last_seated_at (nullable), free_credits (int ≥ 0), restricted (bool), line_hidden (bool) | Database CHECK `free_credits >= 0`. A `wait_weeks(now)` helper returns the whole weeks since `last_seated_at`, or since `joined_at` |
| `Event` (one table) | id (UUID), title, venue_name, venue_address, area, language, starts_at, ends_at, capacity (6), price_paise (29900), status (`scheduled`/`cancelled`), flags seating_done, reveal_done, checkin_done, picks_scripted_done, results_done | Milestone times derive from `starts_at` and `core/policy.py` |
| `SeatRequest` | event, member, created_at, status (`requested`/`seated`/`waitlisted`/`withdrawn`), reason_code, queue_position | Unique (event, member) |
| `Booking` | id (UUID), event, member, state (`held`/`confirmed`/`released`/`expired`/`cancelled`/`cancelled_late`/`cancelled_by_platform`), hold_expires_at, pay_mode (`free_credit`/`paid`/`auto`/null), payment (FK, nullable), checked_in (bool), created_at | Partial unique (event, member) where state is `held` or `confirmed`. `auto` means a synthetic or undriven persona confirmed it; it moves no credit or money |
| `Payment` (simulated) | id (UUID), booking, amount_paise, status (`pending`/`succeeded`/`failed`/`refunded`), ever_succeeded (bool), created_at | Only `pending` can move to `succeeded` or `failed` |
| `Refund` (simulated) | payment (one-to-one), reason, created_at | At most one per payment |
| `CreditLedger` | member, booking, delta (−1 or +1), reason (`consume`/`restore`), created_at | Partial unique (booking) where reason is `consume`; and the same where reason is `restore` |
| `Pick` | event, picker, picked, created_at | Unique (event, picker, picked); CHECK picker ≠ picked. **Every Pick row for an event is deleted at window close** |
| `Match` | id (UUID), event, member_a, member_b (a < b by id), created_at, ended_at (nullable), ended_reason | Unique (member_a, member_b): at most one match per pair, ever |
| `Message` | id (UUID), match, sender, body (at most 500 characters), created_at, hidden (bool) | — |
| `Block` | blocker, blocked, created_at | Unique (blocker, blocked) |
| `PriorPair` | member_a, member_b (a < b), event | Written when a table completes, for every pair of checked-in attendees |
| `Report` | id (UUID), reporter, subject, category, severity (`high`/`normal`), context (`line`/`message`/`conduct`), message (FK, nullable), note (at most 500), status (`open`/`upheld`/`lifted`/`dismissed`), appeal_text, appealed_at, decided_at | — |
| `AuditLog` | actor (Member), action, target_type, target_id, created_at | Every moderator action |

---

## 6. Product rules (normative)

### 6.0 `core/policy.py`

```python
from datetime import timedelta
SEATS_MAX, SEATS_MIN, MIN_RECIPROCAL, ADULT_AGE = 6, 4, 2, 18
SEATING_BEFORE = timedelta(hours=48)       # P1
HOLD_FOR = timedelta(hours=12)             # P2
REVEAL_BEFORE = timedelta(hours=24)        # P3 (also the free-cancellation cutoff)
TABLE_LENGTH = timedelta(minutes=90)       # P4
PICK_WINDOW_AFTER_END = timedelta(hours=24)
MAX_PICKS = 2                              # P5
PRICE_PAISE, GST_RATE_ASSUMED, FREE_FIRST_TABLE_CREDITS = 29_900, 0.18, 1   # P6
SANDBOX_IDLE_EXPIRY = timedelta(days=7)    # P12
MESSAGE_MAX_CHARS = 500                    # P13
HIGH_SEVERITY = {"sexual", "impersonation", "threat", "minor"}             # P11
REPORT_CATEGORIES = {"sexual": "Sexual content or harassment", "impersonation": "Impersonation or fake profile",
                     "threat": "Threats or I feel unsafe", "minor": "May be under 18",
                     "spam": "Spam or scam", "rude": "Rude or disrespectful", "other": "Something else"}
EMERGENCY_NUMBER = "112"                   # P14
HOST_CODE_DEMO = "4821"
RATE_LIMITS = {"sandbox_create_per_ip_hour": 30, "messages_per_member_minute": 10, "reports_per_member_hour": 10}
```

### 6.1 Demo access (AP-3; ER-11; P12)

- **Demo logins.** Show these on the landing page and in the README. They are public by design, and the code compares them with `hmac.compare_digest`.

  | User ID | Password | Starts as |
  |---|---|---|
  | `priya.demo` | `tablemates-priya` | Priya, who is about to book her first table |
  | `arjun.demo` | `tablemates-arjun` | Arjun, Priya's future tablemate |
  | `vikram.demo` | `tablemates-vikram` | Vikram, waiting in the queue |
  | `moderator.demo` | `tablemates-moderator` | The moderator |

- **One-click entry** buttons "Try as Priya" and "Try as Vikram" do the same as logging in.
- **Every login creates a new sandbox.** It is seeded from Appendix B, the session is rotated, and the session points to the sandbox and its lead persona. There is no way to join another sandbox. (A pair link is out of scope; the persona switcher covers both sides.)
- **Persona switcher.** Always visible in the app header: Priya, Arjun, Vikram, Moderator. Switching sets the session member and marks that persona `driven=True` for the rest of the sandbox's life.
- **Demo controls** (always visible, in a "Demo controls" panel):
  - **Skip ahead to: <next milestone label>** (§6.3);
  - **Simulate venue cancellation** (for the next scheduled table);
  - **Reset this sandbox** (deletes it, re-seeds a new one with the same lead persona, and moves the session);
  - **Delete this sandbox** (deletes everything and logs out).
- **Expiry.** On every sandbox creation, delete up to 100 sandboxes whose `last_seen_at` is older than 7 days. The command `python manage.py purge_sandboxes` does the same.
- **Maintenance mode.** The environment variable `MAINTENANCE_MODE=1` makes `/login`, `/demo/*` and `/app/*` return a 503 page, while public pages stay up. There is **no Django admin** and no global action reachable over the web. On Vercel, a changed environment variable takes effect at the next deployment, so redeploy after setting it.
- **Labels.**
  - Every app page shows a top badge: "Synthetic demo: everyone here is fictional".
  - Members carry the badge "Verified cohort member (simulated)".
  - Synthetic members show "Synthetic".

### 6.2 Personas and synthetic behaviour

- **Driven personas** act only when the evaluator acts as them.
- **Undriven personas and synthetic members follow the script** in Appendix B at each milestone:
  - they request seats (seeded);
  - they confirm automatically when seated (`pay_mode="auto"`);
  - they check in at the start, except scripted no-shows;
  - they make their scripted picks when the table ends.
- **Lead persona = Priya:** Priya's seat request for the first table is *not* seeded; the evaluator makes it. For any other lead persona, Priya's request is seeded and she behaves as scripted until someone switches to her.

### 6.3 Sandbox clock and milestones

- `sandbox.now() = timezone.now() + timedelta(seconds=clock_offset_seconds)`.
- **Milestones**, for each event in time order:

  | Milestone | When | Handler |
  |---|---|---|
  | Seating | start − 48 h | §6.4 |
  | Hold expiry | seating + 12 h | §6.5 |
  | Reveal and cutoff | start − 24 h | §6.6 |
  | Table starts | start | auto check-in (§6.6) |
  | Table ends | start + 90 min | scripted picks; the pick window opens |
  | Results | end + 24 h | §6.7 |

- **`advance(sandbox)`** runs inside `transaction.atomic()` on every app request. It:
  - expires holds whose expiry time has passed (and refills);
  - runs each due milestone whose flag is false, in time order, then sets the flag.

  It must be idempotent. Calling it twice changes nothing.
- **Skip ahead** moves to the next *visible* milestone, labelled exactly: "seating", "reveal", "table starts", "table ends (picks open)", "results". Hold expiry is never a skip target; `advance` processes it automatically whenever time passes it. Skipping sets the offset so that `now()` equals that milestone plus 1 minute, then calls `advance`. The button label names the milestone and its time in IST, for example "Skip to: seating for the Tuesday evening table (Sun, 17:30)".
- **Warnings before skipping.** If the driven persona has a pending hold, and the skip would pass its expiry, show a confirmation: "Your seat offer expires at <time>. Skipping will release it." Likewise if the persona is confirmed but not checked in, and the skip would pass the table's end.

### 6.4 Seat requests, seating and the queue (P9; FR-EVT-03, FR-EVT-05; E1)

- A member requests a seat at a scheduled event before its seating milestone. Withdrawing before seating is free.
- **Seating** runs once per event at its milestone. It uses `core/seating.py`, a port of the reference functions `reciprocal`, `exclusion`, `violations`, `find_table`, `queue_order`, `table_for`, `allocate(explain="full")` and `refill_or_cancel` from `docs/reference/e1_seating_probe.py`, with the same ordering and pruning, adapted to plain dataclasses. **Every requester is one candidate pool for one table of up to 6.**
- **Hard constraints** (a table that breaks any of these is never formed):

  | ID | Constraint |
  |---|---|
  | H1 | 4–6 members. Each is active, not restricted, 18 or older, and requested this event |
  | H2 | No blocked pair in either direction. No reporter–subject pair. No `PriorPair` |
  | H3 | Every member has at least 2 reciprocal candidates at the table. Reciprocal means each seeks the other's gender, and each one's age is within the other's range |
  | H4 | A table whose members all share one gender needs every member's `same_gender_ok` |

- **Order and shapes.**
  - The queue is ordered by `wait_weeks` descending, then by `sha256(f"{event.id}:{member.id}")`. **Compute waits at the seating milestone's scheduled time, not at `now()`**, so the result is the same however late the evaluator triggers it.
  - Shapes are tried in this order: (6 seats, everyone with at least 3 candidates), (6, ≥2), (5, ≥2), (4, ≥2).
- **Results.**
  - Seated members get a `Booking(state="held", hold_expires_at=seating+12h)`, and their request status becomes `seated`.
  - Undriven members are confirmed at once (`pay_mode="auto"`).
  - Unseated requesters become `waitlisted`, with a reason code and a queue position. **The position counts only waitlisted members whose reason is a capacity reason**, in queue order.
- **Member-facing reasons:**

  | Code | Text |
  |---|---|
  | `CAPACITY_COMPATIBLE_MEMBERS_SEATED_BY_LONGER_WAIT` | "Others with the same preferences have waited longer. You're #N in the queue for this table. Paying can't move anyone up." |
  | `NO_VALID_TABLE_UNDER_CONSTRAINTS` | "We couldn't form a table that fits everyone's stated preferences this time." |
  | `NO_COMPATIBLE_MEMBERS_IN_POOL` | "Not enough members yet who match your preferences for this table." |
  | `RESTRICTED` | "Your account is under review." |

- **Refill.** When a seat is released before the reveal (hold expired, cancellation, safety exception), call `refill_or_cancel` with the waitlist in queue order:
  - `REFILLED`: the new member gets a hold (or is auto-confirmed if undriven);
  - `KEPT_SMALLER`: nothing else happens;
  - `TABLE_CANCELLED_CREDITS_RESTORED`: run a platform cancellation (§6.5).
- **No guarantee.** Copy never promises a seat or a wait. The `/how-it-works` page explains the expected waits (§6.11).

### 6.5 Booking, credits and simulated payment (P2, P6–P8; FR-EVT-02; SEC-22; E3)

Every write runs in `transaction.atomic()`. Before counting capacity, lock the event row with `select_for_update()`: in production (Postgres) this serialises competing writers. Locally (SQLite, where `select_for_update()` does nothing), set `"OPTIONS": {"transaction_mode": "IMMEDIATE", "timeout": 20}` so that check-then-write is atomic. Do **not** enable WAL; it is unsafe on the fallback host's networked disk.

| Event | Rule |
|---|---|
| Capacity | Bookings that are `held` or `confirmed` never exceed `capacity` |
| Confirm with credit | Only if `held`, the hold has not expired, and `free_credits ≥ 1`. Then `free_credits −= 1`, add a ledger `consume` row, set `confirmed` with `pay_mode="free_credit"`. If already confirmed, do nothing |
| Checkout | GET creates (or reuses) one `pending` Payment for the booking and renders the checkout page. POST outcome `success`: if the payment is `pending`, mark it `succeeded` and `ever_succeeded`. Then, if the booking is `held` and the hold has not expired, set it `confirmed`, `pay_mode="paid"`, `payment=this`. Otherwise (expired, released, or already confirmed) create a `Refund` and mark the payment `refunded`. POST outcome `failure`: a `pending` payment becomes `failed` and the hold stays. Re-posting a processed payment changes nothing and says so |
| Member cancels a hold | The booking becomes `released`; refill |
| Member cancels a confirmed seat up to the cutoff (start − 24 h) | `cancelled`. The credit is restored with a ledger `restore` row, or the payment is refunded, **exactly once**; refill |
| Member cancels after the cutoff | `cancelled_late`. Nothing is restored. The seat is not refilled |
| No-show (not checked in when the table ends) | The booking stays `confirmed` and `checked_in=False`. Nothing is restored. The member cannot pick or be picked |
| Platform cancellation ("Simulate venue cancellation", or the refill outcome) | The event becomes `cancelled`. Every `confirmed` seat becomes `cancelled_by_platform` with a full restore or refund exactly once. Every `held` seat becomes `released`. Requesters keep their wait (`last_seated_at` unchanged) |
| Safety exception | A member who blocks a tablemate after the reveal and before the start gets `cancelled` **with** a restore, even past the cutoff; refill. The blocked member is told nothing |
| Money never buys | Queue position, visibility, picks or safety exceptions. No code path may read payment data during seating |

**Checkout page copy:** "Seat at <table>, <date and time>. ₹299 (incl. 18% GST, assumed). Covers your seat, the host and the table booking. Food and drinks are paid to the café. Free cancellation until <cutoff>. **SIMULATED PAYMENT: no money moves and no card details are collected.**"

The buttons are: [Simulate successful payment] [Simulate failed payment] [Back].

### 6.6 Reveal, venue and attendance (P3, P10; FR-EVT-06, FR-EVT-07; SEC-20)

- **From the reveal until results**, a confirmed member sees:
  - each other confirmed tablemate's first name, age band (3-year bands: 21–23, 24–26, 27–29, 30–32, 33–35), line, intent and the "Verified cohort member (simulated)" badge;
  - the venue name and address.

  There are no photos, surnames, employers, contact details, ages or preferences. A member who is not confirmed sees none of this, by any route. After results, unmatched tablemates disappear from the member's views.
- **Safety tips** on the reveal page:
  - "Meet only at the venue."
  - "Tell a friend where you'll be."
  - "Leave whenever you like."
  - "Emergency: call 112."
  - "You can block or report anyone from here."
- **Check-in.** From the start until the end, a confirmed member can check in by entering the host code, which the demo shows on the page ("Host code for this demo: 4821"). At the start milestone, undriven members are checked in automatically, except scripted no-shows (Appendix B).
- **Conversation cards.** The page shows a static list of 12 light prompts from `core/policy.py` or a template. They are generic, not drawn from members' data.

### 6.7 Picks and results (P5; FR-EVT-08; SEC-21; AC-T4)

- **The pick window** runs from the end to end + 24 h. Only checked-in attendees can pick, and only checked-in attendees can be picked.
- **Picking.** A member picks up to 2 tablemates as "See again" and can change them until the window closes. A third pick is refused. Picks after the close are refused. A repeated identical request changes nothing.
- **Nobody reads picks.** No page or route shows any member's picks, except a member's own current selection during the window. Moderators cannot see picks either.
- **At results, in one transaction:**
  1. For each pair (A, B) where both picked each other, neither has blocked the other, and both checked in, create **one** `Match` if none exists for the pair.
  2. Delete every `Pick` row for the event.
  3. Add a `PriorPair` for every pair of checked-in attendees.
  4. Set `last_seated_at` for every checked-in attendee to the start time.
- **What members see:**
  - "It's mutual with <first name>": messages are unlocked.
  - Or "No mutual picks this time. Nobody will ever see who picked whom."
- **Truth table to test:**

  | A picks B | B picks A | Outcome |
  |---|---|---|
  | yes | yes | Exactly one match; visible to both at results |
  | yes | no | Nothing visible to either, ever; A's pick deleted at results |
  | no | yes | Nothing visible to either, ever; B's pick deleted at results |
  | no | no | Nothing |

  A block by either person before results voids the pair.

### 6.8 Matches and messages (P13; FR-MSG-01–03, FR-MSG-07; FR-MAT-05)

- **Messages** exist only between the two members of an active match. They are text only, trimmed, 1–500 characters, auto-escaped, and limited to 10 a minute per member. The conversation page reloads after sending, and has a "Refresh" link. No real-time features.
- **Unmatch** (either side) sets `ended_at`, hides the messages for both, and shows "This connection has ended." The pair can never match again.
- **Ending a match by block** works the same, and also adds the block effects (§6.9).
- **Scripted opener (SHOULD, cut first).** When a match is created with an undriven persona, that persona posts one message marked "(scripted demo message)".

### 6.9 Block, report, moderation and appeal (P11, P14; FR-SAF-01–04, FR-SAF-09, FR-SAF-11; AC-T5)

- **Block** is available from the reveal page, the results page, a conversation, and a seat on a table. Its effects take hold at once:
  - the pair is never seated together;
  - any match ends, with messages hidden for both;
  - picks between them are voided;
  - after the reveal and before the start, the safety exception applies (§6.5);
  - the blocked member is told nothing beyond "This connection has ended", where a match existed.
- **Report.** Choose a category (§6.0), add an optional note, and attach a context: a line, a message, or conduct (from the results page).
  - A report implies a block.
  - **High severity:** in the same request, the subject gets `restricted=True`. A restricted member cannot request seats, is excluded from seating, cannot send messages, and has their line hidden (and the reported message hidden).
  - **Normal severity:** the report is queued only.
- **Moderator persona.** `/app/moderation` lists the sandbox's reports, high severity first and then oldest first. Each shows the category, both first names, the context text and any appeal. The actions are:
  - **Uphold** (keep or apply the restriction);
  - **Lift** (`restricted=False`; restore the line or message);
  - **Dismiss**.

  Every action writes to `AuditLog`. Members get 404 on every moderation route.
- **Appeal.** A restricted member sees the banner "Your account is restricted while a person reviews a report. [Appeal]". Submitting an appeal stores `appeal_text` and `appealed_at`, and the queue shows it.
- **Seed.** Each sandbox starts with one normal-severity synthetic report, so the queue is never empty (Appendix B).

### 6.10 Visibility matrix (SEC-21; test every row)

| Data | Self | Confirmed tablemate (reveal → results) | Match | Any other member | Moderator |
|---|---|---|---|---|---|
| First name, age band, line, intent | ✓ | ✓ | ✓ | ✗ | Only within a report |
| Exact age, gender, seeks, area, `same_gender_ok` | ✓ | ✗ | ✗ | ✗ | ✗ |
| Picks | Own, during the window | ✗ | ✗ | ✗ | ✗ |
| Messages | Own threads | ✗ | Shared thread | ✗ | Only the message attached to a report |
| Venue name and address | Confirmed, from the reveal | — | — | ✗ | ✗ |
| Payments and credits | Own | ✗ | ✗ | ✗ | ✗ |

Objects belonging to another sandbox, or to another member, return **404**, never 403, so their existence is not confirmed.

### 6.11 Public pages and copy (FR-GRO-01, FR-DEM-09, IR-05, IR-08)

| Route | Content (key copy in Appendix C) |
|---|---|
| `/` | Hero ("Meet first. Match only if you both want to."); the synthetic-demo notice; demo logins and one-click buttons; the problem with swipe apps (3 bullets); how it works (5 steps); what's different (3 points), plus the candid note that stranger tables such as Timeleft exist and how this differs; who it's for; how it makes money (one line); safety (3 bullets); footer |
| `/how-it-works` | The timeline (§6.3), the queue and why there is no guarantee (about 4.7 weeks between seats for the long side if 30% of members are women and half come each week; an estimate, not a promise), cancellation rules, privacy of picks, same-gender tables (opt-in, opened when density allows) |
| `/safety` | Block and report, the categories, what happens next, interim restrictions and appeal, a review target without a 24/7 claim, 112, tips for meeting safely |
| `/privacy` | The demo holds only what you type into your own sandbox. It is deleted on "Delete this sandbox" or after 7 days without use. The hosting providers (Vercel for the app, Neon for the database) keep technical logs such as IP addresses and browser details. Only essential cookies: session and CSRF. Don't enter real personal information. At launch, a full DPDP notice would apply. Contact: the GitHub repository's issues |
| `/terms` | Community guidelines; demo terms (fictional, no real transactions); the cancellation and no-show policy (§6.5); 18+ only |
| `/about` | For evaluators: the problem, the audience, the business model (free first table, ₹299 a seat, what is never sold, contribution per table), how members would join at launch (an opt-in eLitmus invitation, kept hypothetical; density rule; waitlist), metrics and hypotheses (H1–H7 summarised), known limitations |
| `/guide` | The evaluator guide (Appendix A) |
| `/credits` | Third-party components and an AI-use statement (identical to the README) |
| `/healthz` | JSON: `{"ok": true, "db": true, "version": "<settings.VERSION>"}` |

**Footer on every page:** "Tablemates is a working name for a concept built for the eLitmus 'Reinvent the Dating App' assignment. It is not an eLitmus service. All people, venues and payments in this demo are fictional."

### 6.12 Security and privacy (SEC-01–SEC-18)

- **Settings come from the environment:** `SECRET_KEY`, `DEBUG` (default False), `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DATABASE_URL` (required in production; when it is absent, SQLite is used), `MAINTENANCE_MODE`, `VERSION`.
- **Production settings:**
  - `SECURE_PROXY_SSL_HEADER=("HTTP_X_FORWARDED_PROTO","https")`
  - `SECURE_SSL_REDIRECT=True`
  - `SESSION_COOKIE_SECURE=True`, `CSRF_COOKIE_SECURE=True`, `SESSION_COOKIE_HTTPONLY=True`
  - `SECURE_HSTS_SECONDS=3600`
  - `SECURE_CONTENT_TYPE_NOSNIFF=True`
  - `X_FRAME_OPTIONS="DENY"`
  - `SECURE_REFERRER_POLICY="same-origin"`
  - `SESSION_COOKIE_AGE` of 7 days
- **Content-Security-Policy** (custom middleware): `default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'`. No inline scripts or styles.
- **Other protections:**
  - CSRF protection on every POST.
  - The session key is rotated at login.
  - Every object lookup goes through a helper that filters by sandbox and owner.
  - Rate limits (§6.0) use Django's **database cache** (`python manage.py createcachetable`), because serverless function instances do not share memory. They key on the client IP (`X-Real-IP`, then the first `X-Forwarded-For` entry, then `REMOTE_ADDR`).
  - Database connections: `dj_database_url.parse(url, conn_max_age=0, ssl_require=True)`, closing connections after each request, which suits serverless.
  - For local commands, a ~15-line helper in `settings.py` loads `.env` and then `.env.local` (if present) into `os.environ`. No extra package.
- **Logging.** Never log message bodies, notes, passwords or session IDs. Custom 404 and 500 pages; no debug pages in production.
- **Data.** Only seeded fictional data and what evaluators type. Nothing leaves the server.

### 6.13 Accessibility and responsiveness (NFR-USE-02, NFR-A11Y-01)

- **Markup.** Semantic HTML, `lang="en"`, a skip link, labelled form controls, a visible focus style, colour contrast of at least 4.5:1, and no meaning carried by colour alone.
- **Layout.** Mobile first: usable at 360 px wide with no horizontal scrolling, and tap targets of at least 44 px.
- **Keyboard.** The whole evaluator guide can be completed with the keyboard alone.

---

## 7. Screens and routes (member side)

| Route | Method | Purpose |
|---|---|---|
| `/login` | GET, POST | Demo login (§6.1). Shows the notice and the list of demo logins |
| `/demo/start/<persona>` | POST | One-click entry |
| `/app/` | GET | Home: the state card for each table (not requested, requested, waitlisted with # and reason, held with confirm options and expiry, confirmed with cutoff, revealed, at the table with check-in, picks, results); matches; credits and payments; demo controls; persona switcher |
| `/app/events/<id>/request` | POST | Request a seat (or withdraw it before seating) |
| `/app/bookings/<id>/confirm-credit` | POST | Confirm with the free credit |
| `/app/bookings/<id>/checkout` | GET, POST | Simulated checkout (§6.5) |
| `/app/bookings/<id>/cancel` | POST | Cancel (the rules apply; show the consequence before confirming) |
| `/app/events/<id>/table` | GET | Reveal: previews, venue, tips, cards |
| `/app/events/<id>/checkin` | POST | Check in with the host code |
| `/app/events/<id>/picks` | GET, POST | Private picks during the window |
| `/app/matches/<id>` | GET, POST | Conversation; send a message |
| `/app/matches/<id>/unmatch` | POST | Unmatch |
| `/app/members/<key>/block` | POST | Block (only someone you have shared a table or match with) |
| `/app/report` | GET, POST | Report form (subject plus context) |
| `/app/appeal` | POST | Appeal while restricted |
| `/app/moderation` and `/app/moderation/<report_id>/<action>` | GET, POST | Moderator persona only |
| `/app/demo/skip`, `/app/demo/venue-cancel`, `/app/demo/reset`, `/app/demo/delete`, `/app/persona/<key>` | POST | Demo controls |
| `/logout` | POST | Clear the session (the sandbox stays until it expires) |

---

## 8. Tests (Django test runner; `python manage.py test`)

| Module | Must assert | Acceptance |
|---|---|---|
| `test_seating.py` | 1. All E1 fixtures pass: a feasible six; incompatible ages, with no table and reasons; a blocked pair kept apart; age reciprocity in both directions; prior pairs kept apart; inactive, restricted and under-18 members excluded with codes; a long-side backlog (the longest-waiting are seated, queue positions are correct); single-gender tables with and without opt-in; a bisexual member; determinism under input shuffles; refill, keep-smaller and cancel. 2. **300 random pools of 6–10 members compared with exhaustive search:** 0 invalid tables, 0 double seats, 0 cases of no table when one exists, 0 reason disagreements. 3. **The seed world is deterministic:** the first table seats exactly {Priya, Meera, Ananya, Arjun, Kabir, Rahul}; the queue is Dev #1, Vikram #2, Sameer #3; Zoya and Farhan get `NO_COMPATIBLE_MEMBERS_IN_POOL`; the second table seats {Priya, Divya, Tanvi, Dev, Vikram, Sameer} when Priya has requested it | AC-T3 |
| `test_booking.py` | 1. Every row of the §6.5 table. 2. **A property test:** 300 random sequences of 30 operations (request, seat, confirm-credit, checkout success, failure or duplicate, skip time, cancel, venue cancel) over 2 events and 8 members, checking after every step: capacity, one active booking, credits = initial + ledger, no kept payment without a seat, at most one refund per payment, no active booking on a cancelled event, every in-time or platform cancellation restored exactly once, money kept = paid seats × price. 3. **A race test** (`TransactionTestCase`, SQLite test database set to a file in settings `TEST.NAME`): 30 threads compete for 6 seats, giving exactly 6 holds. Close each thread's connection | AC-T2 |
| `test_consent.py` | Every row of the truth table (§6.7); non-attendees and no-shows cannot pick or be picked; a third pick is refused; a late pick is refused; a replay changes nothing; a block before results voids the pair; all picks are deleted after results; previews and venue are visible only as in §6.10 at each stage; no route exposes picks | AC-T4 |
| `test_isolation.py` | The same login twice gives two sandboxes; for **every** object route, a request from another sandbox returns 404; skip, reset and delete act only on the caller's sandbox; the moderator sees only its own sandbox; members get 404 on moderation routes; `/admin/` returns 404; a missing or forged session redirects to `/login`; 20 logins give 20 distinct sandboxes; the sandbox-creation rate limit applies; expiry purges idle sandboxes | AC-T6 |
| `test_safety.py` | Block effects (§6.9); the report implies a block; high severity restricts within the same request and normal severity only queues; a restricted member is excluded from seating and cannot send messages; uphold, lift and dismiss work and are logged; the appeal is stored and shown; a blocked member's direct POST to the conversation is refused; the safety exception restores the seat after the cutoff | AC-T5 |
| `test_pages.py` | Every public page returns 200; the landing page contains the demo notice, the four demo logins and the one-click buttons; the security headers and CSP are present; POST without CSRF is refused (`Client(enforce_csrf_checks=True)`); no template contains `<script>` without `src` or `style=`; `/healthz` returns `ok` | AC-T7, AC-T8 |
| `test_demo_script.py` | **The evaluator guide end to end** through the test client. As Priya: request → skip → hold → confirm with credit → skip → reveal shows 5 tablemates and the venue → skip → check in → skip → pick Arjun → skip → "It's mutual with Arjun" → send a message. Switch to Vikram: queue #2 with the capacity reason. Second table: Priya requests → skip to seating → hold → simulated payment success → confirmed with a payment record; a second success post triggers a refund. Venue cancellation restores. Every step asserts both the page text and the database state | AC-T1, AC-T9 |

**Speed rule.** The whole suite runs in under 2 minutes locally, on SQLite. Keep random tests seeded and sized as stated. Once, at CP7, also run it against a separate Neon branch by setting `DATABASE_URL` to that branch, never the production database. If the race test misbehaves on Postgres, record it and skip it there.

---

## 9. Time plan (IST)

| Day | Time | Checkpoint |
|---|---|---|
| Sat 6 Dec | 09:00–09:30 | CP0 Decisions, repository, host account (owner) |
| | 09:30–11:30 | CP1 Walking skeleton, deployed; E4 part 1 (**OWNER GATE**) |
| | 11:30–14:30 | CP2 Sandboxes, personas, seed, clock |
| | 15:00–19:00 | CP3 Seating, booking, simulated checkout |
| | 19:00–22:00 | CP4 Reveal, check-in, picks, results, messages; deployed (**OWNER GATE**: the core loop is live) |
| | Overnight | The deployed app sits idle (E4 cold-start test) |
| Sun 7 Dec | 08:00–08:15 | E4 part 2: cold start after idle |
| | 08:15–10:30 | CP5 Safety and moderation |
| | 10:30–12:30 | CP6 Public pages, copy, accessibility, mobile |
| | 12:30–14:30 | CP7 Hardening, full suite, production deploy, wipe drill (**OWNER GATE**). **Code freeze 15:00** |
| | 14:30–16:00 | CP8 Acceptance run (**OWNER GATE**) |
| | 16:00–17:30 | CP9 Repository, README, docs, tag v1.0.0 |
| | 17:30–19:00 | CP10 Form submission (owner). Hard stop 23:00 |

**If you are behind**, cut in this order. Never cut the items in the last line.

| Order | Cut |
|---|---|
| 1 | The scripted opener message (§6.8) |
| 2 | Conversation cards: reduce to 5 prompts |
| 3 | The `/guide` page: the guide stays in the README and on the landing page |
| 4 | Moderator actions: reduce to Lift and Dismiss |
| 5 | Last resort, only if CP4 is not green by Sat 23:00: replace free-text messages with a single structured "Suggest meeting again: Sat / Sun, morning / evening" proposal that the other side accepts or declines |
| Never | Sandbox isolation; booking invariants; consent rules; block and report; honest labels; the tests for those; deployment; README run steps |

---

## 10. Checkpoints

Each checkpoint lists what to build, the evidence that it is finished ("Done when"), and its commit. **OWNER GATE** means Codex stops until the owner replies "continue".

### CP0: Decisions, repository, host account (owner, 30 min)

**Build:**

1. Confirm §1.
2. Create a **public** GitHub repository named `tablemates`. Add:
   - this file and `AGENTS.md` at the root;
   - `docs/foundation/` (from the starter zip);
   - `docs/reference/` (the three probe scripts);
   - an empty `docs/JOURNEY_NOTES.md` headed "Facts only. Owner edits before submission."
3. Create a Vercel account with "Continue with GitHub" (Hobby plan). Neon is added from inside Vercel at CP1, so it needs no separate sign-up. Create a PythonAnywhere account only if CP1 has to fall back.
4. Decide whether `docs/foundation/` stays in the public repository. It quotes the assignment brief, and `docs/foundation/sources/` holds the brief and form text. The build does not depend on either, so if you would rather not publish them, remove the folder and keep only `docs/DECISIONS.md`.

**Done when:** the repository exists with these files, and the host account exists.

**Commit:** `CP0: decisions, plan and foundation docs`.

### CP1: Walking skeleton, deployed (E4 part 1) **OWNER GATE**

**Build:**

- the Django project and settings (§6.12), with environment-driven configuration;
- `core` app, `base.html`, `app.css`, a placeholder landing page with the demo notice, `/healthz`, 404 and 500 templates;
- the security-headers and CSP middleware, and the maintenance middleware;
- `requirements.txt`, `.python-version` (`3.12`), `.env.example`, and a `.gitignore` excluding `.venv/`, `.env`, `.env.local`, `.vercel/`, `db.sqlite3`, `test_db.sqlite3`, `staticfiles/` and `__pycache__/`;
- `STATIC_ROOT` set (Vercel runs `collectstatic` itself), `WSGI_APPLICATION = "tablemates.wsgi.application"`, and the database cache;
- `docs/DEPLOY.md` (§12), and a README skeleton;
- tests: `test_pages.py` (the landing page, health check, headers).

**Owner:** deploy following `docs/DEPLOY.md` §A (Vercel and Neon). Open the URL on a phone and on a laptop.

**Done when:**

1. `python manage.py test` passes.
2. With production variables set, `python manage.py check --deploy` reports no warnings. Any remaining warning is explained in `docs/DECISIONS.md`.
3. The deployed URL serves `/` and `/healthz` over HTTPS on both devices.
4. `/healthz` shows `"db": true`. `docs/ACCEPTANCE_LOG.md` records E4 part 1: URL, date and time, devices, first-load time, and Vercel's usage (invocations, active CPU) and Neon's compute before and after 10 page loads.
5. **Decide the host now.** If Vercel or Neon fails (Django is not detected, the database is unreachable, or requests error), switch to `docs/DEPLOY.md` §B, PythonAnywhere with SQLite, before 12:00.

**Commit:** `CP1: walking skeleton deployed`.

### CP2: Sandboxes, personas, seed, clock

**Build:**

- the models from §5 that this checkpoint needs (Sandbox, Member, Event, SeatRequest), with migrations;
- `seed.py` (Appendix B);
- demo login and one-click entry (§6.1);
- the persona switcher and the driven flag;
- `clock.py` with `now()`, the milestone list, and `advance()`, initially with stub handlers;
- the demo controls: skip ahead (with labels), reset, delete;
- expiry purge and the `purge_sandboxes` command;
- the sandbox-creation rate limit;
- the home page shell with the event cards and request or withdraw.

**Tests:** `test_isolation.py` (the parts available now) and a seed test (15 synthetic members plus 3 personas and a moderator; 2 events; seeded requests per Appendix B).

**Done when:**

1. Tests pass.
2. Logging in as `priya.demo` in two browsers gives different sandbox labels.
3. Skipping ahead in one leaves the other's clock unchanged.
4. Reset and delete work.

**Commit:** `CP2: sandboxes, personas, seed world, clock`.

### CP3: Seating, booking, simulated checkout

**Build:**

- `seating.py`, the pure port (§6.4), and `seating_service.py` (applies the results, positions, reasons, refill);
- the milestone handlers for seating and hold expiry;
- `booking.py` (§6.5): confirm-credit, checkout, cancel, platform cancellation, ledger, refunds;
- the checkout page, and the credits and payments panel on the home page;
- "Simulate venue cancellation".

**Tests:** `test_seating.py` and `test_booking.py` in full.

**Done when:**

1. Tests pass.
2. Manually: Priya requests, skips to seating, sees the hold with its expiry, and confirms with her credit (credits 1 → 0).
3. Switching to Vikram shows "#2" and the capacity reason.

**Commit:** `CP3: seating, booking and simulated checkout`.

### CP4: Reveal, check-in, picks, results, messages **OWNER GATE**

**Build:**

- the reveal page (§6.6) with previews, venue, tips and cards;
- check-in with the host code, and the auto check-in and no-show script;
- the picks page (§6.7) and the scripted picks;
- the results handler (matches, pick deletion, prior pairs, `last_seated_at`);
- matches and the conversation page (§6.8), and unmatch;
- the warnings on skip-ahead (§6.3).

**Tests:** `test_consent.py` and `test_demo_script.py` (the Priya, Vikram and second-table paths).

**Owner:** deploy, then run the evaluator guide (Appendix A) on a phone with a stopwatch.

**Done when:**

1. Tests pass.
2. The deployed guide reaches "It's mutual with Arjun" and a sent message within 3 minutes. Record the time in the acceptance log.

**Commit:** `CP4: reveal, picks, results and messages`.

### CP5: Safety and moderation

**Build:**

- block (all effects, including the safety exception) and report (categories, severity, implied block, interim restriction);
- the effects of a restriction across seating, messaging and lines;
- the moderator queue and actions with `AuditLog`;
- appeals;
- the seeded normal report.

**Tests:** `test_safety.py`.

**Done when:**

1. Tests pass.
2. Manually: as Priya, report Arjun for impersonation; Arjun is restricted at once. Switch to Arjun: the restriction banner shows; appeal. Switch to the moderator: the report and appeal are visible; lift the restriction, and the audit log shows the action.

**Commit:** `CP5: safety, moderation and appeal`.

### CP6: Public pages, copy, accessibility, mobile

**Build:**

- `/`, `/how-it-works`, `/safety`, `/privacy`, `/terms`, `/about`, `/guide`, `/credits` with the final copy (§6.11, Appendix C);
- the footer;
- meta description and Open Graph tags (title and description, no images);
- the accessibility pass (§6.13).

**Tests:** `test_pages.py` in full.

**Done when:**

1. Tests pass.
2. Manually, AC-T7: on a 1366 × 768 laptop the hero, notice, difference and demo logins are visible without scrolling; on a 390 × 844 phone they are visible within one scroll.
3. The guide can be completed with the keyboard only.

**Commit:** `CP6: public pages, copy and accessibility`.

### CP7: Hardening, full suite, production deploy (E4 part 2) **OWNER GATE**

**Closure decision, 8 December 2026:** the owner instructed the agent to take the required decisions and close CP7. Close using the passing local suite, production service self-check, live guide/header checks and disposable recovery drill, with the explicitly accepted evidence exceptions in `docs/ACCEPTANCE_LOG.md` under "CP7 closure". Those exceptions are not test passes: the interrupted full PostgreSQL suite, combined overnight-resume measurement and Neon billing usage remain unverified. Do not delete or weaken tests. The production no-flush/no-reset guardrail continues to override the original wipe instruction. CP7 closes with these exceptions; CP8 still requires a separate continuation.

**Build:**

- the message and report rate limits;
- logging hygiene;
- the `demo_selfcheck` command (runs the Priya path on a temporary sandbox through the services, prints PASS or FAIL, then deletes the sandbox);
- the final `docs/DEPLOY.md`, with the wipe drill.

**Owner:**

1. Deploy.
2. Run `python manage.py demo_selfcheck` from your machine with the production direct `DATABASE_URL` held only in the process environment, then clear it. It works through the services and cleans up after itself. Do not store production credentials in `.env.local`.
3. Check the headers with `curl -sI https://<host>/`.
4. **Recovery drill (owner guardrail supersedes original production wipe).** Use a new disposable local database, migrate/seed it, flush only that verified temporary database, then verify health and a fresh login. Never flush or reset production. Record the limited scope; this does not prove production wipe recovery.
5. Record E4 part 2: the overnight cold-start time (function start plus Neon resume), the wipe drill result, and Vercel's and Neon's usage after 3 full guide runs. Neither free plan expires.

**Done when:**

1. The full suite passes locally.
2. `demo_selfcheck` prints PASS on the server.
3. The headers are present.
4. Every E4 item has an actual result or an explicit accepted exception in the acceptance log, under the owner's 8 December CP7 closure delegation. Do not relabel incomplete measurements as passes.

**Code freeze** after this checkpoint: only fixes for failing acceptance criteria.

**Commit:** `CP7: close checkpoint with documented verification exceptions`.

### CP8: Acceptance run **OWNER GATE**

Run §11 against the deployed URL and log every result in `docs/ACCEPTANCE_LOG.md`. Fix only failures. Re-run the full suite after every fix.

**Done when:** every acceptance criterion has a result. Any that could not be run (for example, if three testers were not available) is recorded as "not run", with the reason. **Never record a pass that did not happen.**

**Commit:** `CP8: acceptance log`.

### CP9: Repository, documentation, tag

**Build:**

- the final README (Appendix D);
- `docs/DECISIONS.md`: the architecture and key product decisions with their reasons, linking to `docs/foundation/`, plus the build-time decisions;
- `docs/CODE_TOUR.md`, for interview preparation:
  - a module-by-module walkthrough;
  - where each invariant is enforced, and the test that proves it;
  - how one request flows;
  - the five most likely interview questions, each with the file and line to show;
- `docs/SUBMISSION.md` (§13), with the form fields and the links.

**Owner:** clone the repository into a fresh folder and follow the README.

**Done when:**

1. A fresh clone runs and its tests pass by following the README alone, in under 10 minutes.
2. `git grep -nE "SECRET_KEY\s*=\s*['\"][^'\"]{20,}"` finds nothing secret, and `.env` is not committed.
3. The repository is public, and tag `v1.0.0` is pushed.
4. The deployed app runs the tagged commit (`/healthz` shows `version` = `v1.0.0`).

**Commit:** `CP9: documentation and v1.0.0`.

### CP10: Submission (owner)

Fill in the form using `docs/SUBMISSION.md` (§13):

- paste the complete URLs;
- put the demo logins next to the hosting link;
- write Q7–Q10 yourself.

Submit, and keep the confirmation.

**Done when:** the form is submitted before 23:00 on 7 Dec 2026.

---

## 11. Acceptance run (CP8; the review's minimal set A1–A8)

Log each result with the date and time, device and browser, tester, result, and notes.

| ID | Protocol (deployed URL) | Pass rule |
|---|---|---|
| AC-T1 | Three people new to the product (at least one on a phone, one on a laptop), each in a fresh browser, start from the landing page using a published demo login, without help | All three reach a mutual result and send a message within 3 minutes. Record each time. If fewer than three testers are available, run what you can and record "not run" for the rest |
| AC-T2 | The automated `test_booking.py` passes, **plus** manually: confirm with credit; pay (simulated) for the second table; cancel before the reveal (restored); cancel after the reveal (not restored); venue cancellation (restored); a late success (open the checkout, skip past the hold in another tab, then succeed: refunded) | All outcomes are as §6.5; the checkout is labelled simulated, with no card fields |
| AC-T3 | `test_seating.py` passes | 0 invalid tables, 0 false empty results, 0 reason disagreements; seed determinism |
| AC-T4 | `test_consent.py` passes, **plus** manually: pick Kabir only (no match, nothing visible); reset; pick Arjun (match) | As §6.7 and §6.10 |
| AC-T5 | `test_safety.py` passes, **plus** the CP5 manual run; the safety centre shows 112 and no 24/7 claim | As §6.9 |
| AC-T6 | `test_isolation.py` passes, **plus** two browsers with the same login on the deployed URL | Isolated |
| AC-T7 | The landing page on 1366 × 768 and 390 × 844 | As CP6 |
| AC-T8 | The CP9 fresh-clone check; the privacy notice appears before the first interaction; "Delete this sandbox" removes all its data and returns to the landing page, and the old session no longer opens anything (redirect to `/login`) | All true |
| AC-T9 | Primary: the evaluator guide's five scenarios (attended table; one-sided pick; a pick not returned; a mutual pick; Vikram's wait and reason, plus "paying can't move anyone up"). Secondary: at least two of three testers name the private mutual reveal or the no-contact-unless-mutual rule unprompted | The primary must pass. The secondary is recorded |
| AC-T10 | Warm load of `/` (`curl -s -o /dev/null -w "%{time_total}"`), and a cold load after at least 30 minutes idle. Repeat on 3 separate days, from 7 Dec onwards (days 2 and 3 fall after submission) | Warm load within 3 s, cold start measured. Over 15 s, disclose it on the landing page. Monitoring, never an uptime promise |

---

## 12. Deployment runbook (summary for `docs/DEPLOY.md`)

### A. Vercel with Neon (primary)

1. Push the repository to GitHub (public). Work on `main` only, so preview deployments never touch the production database.
2. In Vercel, add a new project and import the repository. Vercel detects Django from `manage.py`. No build command is needed: it runs `collectstatic` itself because `STATIC_ROOT` is set.
3. In the project's **Storage** tab, add **Neon** Postgres on the free plan and connect it to the project. Vercel then sets `DATABASE_URL` and the related variables. Prefer the pooled connection string.
4. Under **Environment Variables (Production)**, add:
   - `SECRET_KEY` (random, 50 or more characters);
   - `DEBUG=0`;
   - `ALLOWED_HOSTS=<project>.vercel.app`;
   - `CSRF_TRUSTED_ORIGINS=https://<project>.vercel.app`;
   - `VERSION=<checkpoint or tag>`.
5. **Migrations run from your machine.**
   - With the Vercel CLI (needs Node): `vercel link`, then `vercel env pull .env.local`.
   - Without the CLI: copy `DATABASE_URL` from the Neon or Vercel dashboard into `.env.local` yourself.
   - Then run:
     ```
     python manage.py migrate
     python manage.py createcachetable
     ```
   - Never commit `.env.local`.
6. Deploy by pushing to `main`, or with **Redeploy** in Vercel. Check that `/healthz` shows `"db": true`, then open the site on a phone and a laptop.
7. **Later changes.** Every push to `main` deploys. If a change adds a migration, run step 5's `migrate` against production **before** pushing the code that needs it. Keep migrations additive.
8. **Limits.** Vercel Hobby: about 1 million invocations and 4 hours of active CPU a month; a team that exceeds its limits can be paused. Neon free: 1 GB storage and 100 CU-hours a month, suspended after 5 idle minutes. Check both usage pages after the E4 runs.
9. **Terms.** Hobby is for "personal or non-commercial use". Never add real payments, ads or paid features to this deployment.

### B. Fallback: PythonAnywhere free account (SQLite)

Use this only if E4 fails on Vercel.

1. In a Bash console:
   ```
   git clone https://github.com/<you>/tablemates.git
   cd tablemates
   python3.12 -m venv ~/.venvs/tablemates
   source ~/.venvs/tablemates/bin/activate
   pip install -r requirements.txt
   ```
2. Create `.env` with `SECRET_KEY`, `DEBUG=0`, `ALLOWED_HOSTS=<username>.pythonanywhere.com`, `CSRF_TRUSTED_ORIGINS=https://<username>.pythonanywhere.com` and `VERSION`. Leave out `DATABASE_URL`, so SQLite is used.
3. Run:
   ```
   python manage.py migrate
   python manage.py createcachetable
   python manage.py collectstatic --noinput
   ```
4. In the Web tab, add a web app with manual configuration and the same Python version. Then:
   - set the virtualenv path;
   - edit the WSGI file to add the project path and load the Django application;
   - turn on **Force HTTPS** if offered;
   - reload.
5. **To update:** `git pull`, then `migrate` and `collectstatic`, then reload.
6. **Expiry.** The free web app expires about a month after creation. Extend it from the Web tab, and set reminders for 20 Dec and the interview week.

### E4 checklist (record each item in `docs/ACCEPTANCE_LOG.md`)

| # | Item |
|---|---|
| 1 | Deployed from a fresh account |
| 2 | Opened from a fresh browser and from a phone |
| 3 | Cold start after overnight idle (function start plus database resume) |
| 4 | Wipe drill (CP7) |
| 5 | Vercel usage (invocations, active CPU) and Neon usage (compute, storage) after 3 guide runs |
| 6 | Plan limits noted (§12 A8). Neither plan expires. On the fallback host, the expiry date with a reminder |
| 7 | Terms read: Vercel Hobby is "personal or non-commercial use". The owner confirms this unpaid assignment with simulated payments fits, or changes host |

---

## 13. Submission pack (`docs/SUBMISSION.md`)

| Form field | What to enter |
|---|---|
| 1–4 Email, candidate ID, registered email, name | The owner's own details |
| 5 Project hosting link | The complete URL `https://<project>.vercel.app/`, followed by: "Demo logins (fictional, each opens a private sandbox): priya.demo / tablemates-priya · vikram.demo / tablemates-vikram · arjun.demo / tablemates-arjun · moderator.demo / tablemates-moderator. Start at /guide for a 3-minute walkthrough." These are public demo credentials, not personal passwords |
| 6 GitHub repository link | The complete URL; the repository must be public |
| 7 Go-to-market and scaling | **Written by the owner** from `docs/foundation/PRODUCT_THESIS.md` §11 and the appendix talking points |
| 8 Monetising | **Written by the owner** from §10 and the appendix |
| 9 Hypotheses, USPs, segment, why it wins | **Written by the owner** from §2, §6, §12.2 and the appendix. Mention the Timeleft overlap candidly, and the narrow, testable difference |
| 10 Journey | **Written by the owner** from `docs/JOURNEY_NOTES.md` and the git history. True, brief, by day |

---

## 14. After submission (8–22 Dec)

| When | Task |
|---|---|
| Daily until 22 Dec | Open `/healthz` and `/` once a day, and log AC-T10. Do not deploy changes after submission, except to fix an outage. If you do, tag it `v1.0.x` and note it |
| Before the 15 Dec interview | Study `docs/CODE_TOUR.md`; be able to show where each invariant is enforced and tested; rehearse the reasoning in `docs/DECISIONS.md` |
| Weekly | Check Vercel's and Neon's usage pages. Nothing expires on either free plan (on the fallback host, renew the web app before its expiry date) |

---

## 15. Out of scope (do not build)

Swiping or feeds, photos, AI features, real sign-up or account recovery, email, SMS, push, payment providers or test modes, maps or GPS, websockets or real-time features, group chat, friend connections, seat packs, referrals, "bring a friend", a second table format, a pair link, an admin console or Django admin, analytics, a PWA or offline mode, external fonts or CDNs, multiple tables per event, real venues or real people, eLitmus logos or data.

---

## Appendix A: Evaluator guide (on `/guide`, in the README and summarised on the landing page)

**3 minutes, any device.**

1. On the landing page, click **Try as Priya**, or log in as `priya.demo` / `tablemates-priya`. You get your own private sandbox.
2. On the first table card, click **Request a seat**. It's free to ask.
3. Click **Skip to: seating**. You're seated. Your first table is free: **Confirm with free credit**.
4. Click **Skip to: reveal**. Meet your five tablemates: first names, age bands and one line each. No photos. See the café (fictional).
5. Click **Skip to: table starts**, then **Check in** with host code **4821**.
6. Click **Skip to: table ends** (picks open). Privately mark up to two people **See again**. Try Arjun.
7. Click **Skip to: results**. It's mutual with Arjun, so you can message him. Anyone you picked who didn't pick you back never finds out.
8. Switch to **Vikram** (top bar). He's #2 in the queue, with the reason. Paying can't move anyone up.
9. Optional:
   - book Priya's second table and pay ₹299 (simulated);
   - report someone and switch to the **Moderator**;
   - try **Simulate venue cancellation**.

## Appendix B: Seed world (deterministic; created for every sandbox)

All of these people are fictional and synthetic. Ranges are the ages each person accepts. All members are in Bengaluru. Intent is "Serious dating". `same_gender_ok` is False for everyone.

"Wait" is the whole number of weeks at E1's seating time S1. **Seed it as `joined_at = S1 − wait × 7 days − 1 day`, with `last_seated_at = None`.** The extra day makes every unseated member's wait rise by exactly 1 at E2's seating (6.7 days later), which keeps the E2 queue free of ties. Joseph is the exception: he joins at S1 + 3 days, so his wait at E2 is 0.

| Key | Kind | Gender → seeks | Age (range) | Wait | Line |
|---|---|---|---|---|---|
| priya | persona | W → M | 26 (25–31) | 0 | Weekend trekker. Will judge your filter-coffee opinions. |
| arjun | persona | M → W | 27 (24–30) | 5 | Learning the tabla, badly. Ask me about it anyway. |
| vikram | persona | M → W | 29 (25–32) | 2 | Cricket on Sundays, sketchbook on weekdays. |
| meera | synthetic | W → M | 27 (25–32) | 1 | Bookshop wanderer; always carrying one novel too many. |
| ananya | synthetic | W → M | 25 (24–30) | 2 | Amateur baker. My banana bread has fans. |
| zoya | synthetic | W → W | 26 (23–30) | 3 | Pottery classes and long walks. |
| divya | synthetic | W → M | 28 (25–33) | 1 (2 at E2) | Swims at 6 am. Please don't hold that against me. |
| tanvi | synthetic | W → M | 27 (24–32) | 0 (1 at E2) | Theatre on weekends, spreadsheets on weekdays. |
| kabir | synthetic | M → W | 28 (24–30) | 4 | Cycles to work, complains about it daily. |
| rahul | synthetic | M → W | 26 (23–29) | 4 | Board-game collector; teaches any game in five minutes. |
| dev | synthetic | M → W | 30 (26–33) | 3 | Trying every dosa place in the city, one weekend at a time. |
| sameer | synthetic | M → W | 25 (22–28) | 1 | Podcast addict, part-time plant parent. |
| nikhil | synthetic | M → W | 27 (24–31) | 0 (1 at E2) | Learning Kannada one auto ride at a time. |
| joseph | synthetic | M → W | 26 (23–30) | joins S1 + 3 days (0 at E2) | Guitar, street food, terrible jokes. |
| farhan | synthetic | M → M | 29 (25–33) | 2 | Runs half-marathons, cooks a serious biryani. |
| neha | moderator | — | — | — | (no profile) |

Personas start with `free_credits=1`. Synthetic members confirm with `pay_mode="auto"`.

**Events.** Creation date D, in IST:

| Event | Time | Venue |
|---|---|---|
| E1 "<weekday> evening table" (title computed from its date) | D+3 at 17:30, 90 min | "The Filter Room (fictional café)", 12 Example Road, Indiranagar (fictional) |
| E2 "<weekday> brunch table" (title computed from its date) | D+10 at 11:00 | "Sunday Brunch Room (fictional café)", 7 Sample Street, Koramangala (fictional) |

Both are in English, with 6 seats and a price of ₹299.

**Seeded requests:**

- **E1:** meera, ananya, zoya, arjun, kabir, rahul, dev, vikram, sameer, farhan, plus priya unless she is the lead persona.
- **E2:** divya, tanvi, dev, vikram, sameer, nikhil, joseph. Priya requests it herself in the guide.

**Expected seating** (asserted by tests; verified against the reference allocator on 6 Dec):

- **E1** = {arjun, rahul, kabir, ananya, meera, priya}. Waitlist: dev #1, vikram #2, sameer #3 (capacity reason). Zoya and farhan get `NO_COMPATIBLE_MEMBERS_IN_POOL`.
- **E2**, with Priya's request = {dev, vikram, divya, sameer, tanvi, priya}. Waitlist: nikhil #1, joseph #2.

**Script for undriven members:**

| Moment | Script |
|---|---|
| E1 start | Everyone checks in except **rahul**, a no-show who demonstrates that no-shows cannot pick or be picked. Priya still has 2 candidates |
| E1 picks | arjun → priya; kabir → priya, ananya; ananya → kabir; meera → arjun |
| E2 start | Everyone checks in |
| E2 picks | vikram → priya; dev → tanvi; tanvi → dev |

**Seeded report:** normal severity, "spam", by meera about farhan's line, status open.

## Appendix C: Copy deck (key strings)

- **Hero:** "Meet first. Match only if you both want to."
- **Sub:** "A seat at a small hosted table with five people from your world. Afterwards, privately say who you'd like to see again. Nothing is shown unless it's mutual."
- **Demo notice:** "This is a synthetic demo. Everyone here, including the cafés and payments, is fictional. Each login opens your own private sandbox, deleted after 7 days without use. Please don't enter real personal information."
- **What's different:**
  - No swiping and no chat before you meet.
  - No contact afterwards unless you both chose each other.
  - A fair, explained queue that money can't jump.
- **Candid note:** "Stranger dinners exist, and Timeleft runs singles tables in some cities. Our difference is narrower: no contact of any kind unless you both privately chose each other, and a queue that explains itself."
- **Money:** "Your first table is free. After that, a seat is ₹299. Everything else is free, and nothing, including visibility or your place in the queue, is for sale."
- **Results, mutual:** "It's mutual with {name}. Say hello."
- **Results, none:** "No mutual picks this time. Nobody will ever see who picked whom."
- **Waitlisted:** see the reasons in §6.4.
- **Restricted:** "Your account is restricted while a person reviews a report. You can appeal."

## Appendix D: README outline (CP9)

1. **Title and paragraph** (§2), live URL, demo logins, "Evaluate in 3 minutes" (Appendix A).
2. **Why it's built this way:** the problem, the insight (meet first, consent-first follow-up, an explained queue), what was deliberately left out, and the honest comparison with Timeleft. Link to `docs/DECISIONS.md` and `docs/foundation/`.
3. **What works in this demo, and what is simulated:** cohort verification, payments, venues and people are simulated.
4. **Business model and go-to-market**, in brief. Link to `/about`.
5. **Safety, privacy and legal approach** for the demo and at launch.
6. **Run locally:**
   ```
   python3.12 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   python manage.py migrate
   python manage.py createcachetable
   python manage.py runserver
   ```
   On Windows, use `py -3.12 -m venv .venv` and `.venv\Scripts\Activate.ps1`. Then open `http://127.0.0.1:8000`. Without `DATABASE_URL`, the app uses SQLite. Tests: `python manage.py test`.
7. **Deploy:** link to `docs/DEPLOY.md`.
8. **Architecture:** the stack, layout, request flow and invariants. Link to `docs/CODE_TOUR.md`.
9. **Tests and acceptance:** what the tests prove. Link to `docs/ACCEPTANCE_LOG.md`.
10. **Third-party components:**
    - Django (BSD-3-Clause);
    - WhiteNoise (MIT);
    - dj-database-url (BSD); psycopg (LGPL-3.0);
    - no templates or UI kits.
11. **AI use:** "Code was generated with an AI coding agent (OpenAI Codex) from a specification the owner approved, then reviewed and tested by the owner. Product research and planning documents were drafted with AI assistance (Anthropic's Claude) and reviewed independently with another AI model (ChatGPT). Product decisions are the owner's." Edit to match what actually happened.
12. **Known limitations:**
    - synthetic only;
    - one table per event;
    - serverless cold starts after idle (the function and the database);
    - no real-time messages;
    - the seating search is a reference design that needs a solver at scale;
    - same-gender tables need density;
    - English only.
13. **Author:** Saksham.
