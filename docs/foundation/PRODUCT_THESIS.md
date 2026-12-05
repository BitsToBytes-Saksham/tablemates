# Product thesis: Tablemates (working name)

> The proposed product direction for the eLitmus "Reinvent the Dating App" assignment. It covers the problem, who the product is for, what will be built by 6 Dec, how it earns money and how we will know whether it works. This is decision HD-01 in REQUIREMENTS.md, written with its Appendix A template.
>
> Version 0.2 is the Gate A remediation of v0.1. It narrows D2 to **D2-lite**:
>
> - one format;
> - date-only, consent-first picks;
> - explicit seating and booking rules;
> - a synthetic-only public demo.
>
> Evidence references such as [W12] point to PRODUCT_RESEARCH.md §11. The comparison, rescoring and feasibility work is in SOLUTION_EVALUATION.md §12. The probe records are in `experiments/gateA/README.md`.

| Field | Value |
|---|---|
| Document | PRODUCT_THESIS.md |
| Version | 0.2 (Gate A remediation, 30 Nov 2026). v0.1 is preserved at git tag `gateA-reviewed` |
| Owner | Saksham (founder for this assignment) |
| Submission deadline | 7 Dec 2026 (owner decision, HD-18). The proposed target is 6 Dec, keeping 7 Dec as buffer (AP-2). The interview is on 15 Dec 2026 |
| Status | **Proposed. It is not adopted until the owner records AP-1, AP-2 and AP-3 (§16). There is no default on silence** |
| Name | "Tablemates" is a working name. No trademark search has been done (LR-14), so it must be checked before any real launch |

## The thesis in one paragraph

For early-career professionals from eLitmus's 2020–23 cohort who want a serious relationship but are tired of apps that produce chat instead of dates, **Tablemates replaces swiping with a seat at a small hosted table at a public café**. After the table, each person privately marks up to two tablemates they would like to see again. **Nothing is shown to anyone unless the interest is mutual**: there is no rejection signal, no group chat and no way to contact a tablemate afterwards without a mutual pick. Seats are allocated by a transparent queue with stated reasons, and nobody can pay to move up. The first table is free; after that a seat costs about ₹299.

Stranger tables, including singles tables, already exist; Timeleft is the closest competitor and is described honestly in §6. Our difference is narrow and testable:

- consent-first, private mutual reveal, and no post-event contact without it;
- fair, explained seat allocation;
- a cohort-verified community, if eLitmus agrees.

## What changed from v0.1

| Change | Why (Gate A finding) |
|---|---|
| One format: a hosted table of six at a public café, about 90 minutes. Coffee-for-four, dinner and "bring a friend" are deferred | Scope (F03). A six-seat table is also more robust to no-shows (F09) |
| Picks are date-only ("See again", at most two). The friends path is deferred. Results appear at window close; one-sided picks are deleted | Implied friend consent and contradictory visibility (F04) |
| A written seating rule: reciprocal preferences in both directions, no guarantee, and honest limits on same-gender tables | F05. Probe E1 passed |
| A written booking rule: holds, cutoffs, refunds, late payments | F07. Probe E3 passed |
| The public demo is synthetic-only, with a new private sandbox per login | F06, F08. Probe E2 passed; E4 has not been run |
| Competitor overlap acknowledged feature by feature | F02 |
| Economics corrected: 0–6 paid seats per table, host-cost sensitivity and the short-side cap | F10 |
| Pilot hypotheses get cohorts and windows. Reports are no longer a target to minimise | F11 |
| Count-based automatic holds replaced by severity-based interim restrictions with review and appeal | F12 |
| No employer-sponsored tables and no referral queue credit | F13 |
| "Guaranteed" wording removed. Approvals have no default | F15, F16 |

## Contents

- [1. Problem](#1-problem)
- [2. Target audience](#2-target-audience)
- [3. Value proposition](#3-value-proposition)
- [4. The solution](#4-the-solution) (core loop, rules, consent, lifecycle, seating, booking, demo boundary, safety)
- [5. Evidence for this direction](#5-evidence-for-this-direction)
- [6. Differentiation](#6-differentiation)
- [7. Core user journeys](#7-core-user-journeys)
- [8. MVP scope](#8-mvp-scope)
- [9. Explicit non-goals](#9-explicit-non-goals)
- [10. Business model](#10-business-model)
- [11. Go-to-market and growth](#11-go-to-market-and-growth)
- [12. Success metrics and acceptance criteria](#12-success-metrics-and-acceptance-criteria)
- [13. Technical and operational feasibility](#13-technical-and-operational-feasibility)
- [14. Assumptions, risks and limitations](#14-assumptions-risks-and-limitations)
- [15. Alternatives considered](#15-alternatives-considered)
- [16. Decisions and approvals](#16-decisions-and-approvals)
- [Appendix: talking points for form questions 7–9](#appendix-talking-points-for-form-questions-79)

---

## 1. Problem

**Who.** Members of eLitmus's 2020–23 cohort: engineering and IT graduates aged roughly 23–30, early in their careers, many of whom have moved to an IT hub for work (S-05, S-11, ASM-04).

**What goes wrong today.** The grades are those of PRODUCT_RESEARCH.md. C means a vendor or commercial survey: a signal about the market, not a measurement of this cohort.

| Problem | Evidence | Grade |
|---|---|---|
| Matches rarely become meetings | Two in three app users never met a match in person; 70% call swiping futile [W9] | C |
| Women are overwhelmed and unsafe | Three in four women feel overwhelmed [W10]; 83% report online harassment [W5]; fake and AI-generated profiles are common [W6, W7]. Qualitative research on Indian women's experiences supports privacy and harm reduction as design priorities, though it gives no prevalence figure for this cohort. These studies are cited by the Gate A review as its sources R10 and R11 (PRODUCT_REVIEW.md §10) and were not re-checked here | C; qualitative |
| Men are invisible | Women are about 29–31% of engineering enrolment [W1, W2] and about a quarter of dating-app users [W3, W4]; online attention concentrates on the most desirable profiles [W48] | B, C, A |
| Intent is unclear | 85% of Indian singles say they want a long-term relationship [W12] | C |
| Paying feels like paying for nothing | Very low subscription revenue from India [W23]; the form's own premise that users will not pay (F-08) | B |
| Meeting strangers is intimidating | Writers describe nerves before stranger dinners [W75]; structure is marketed to introverts [W68] | B, C |

**Root cause (an inference from the evidence).** Today's apps put a long, profile-based screening phase before the only reliable test of chemistry, which is meeting. Pre-meeting traits did not predict pair-specific attraction in one speed-dating dataset [W47], and a major review found no compelling evidence for matching algorithms [W49]. Neither shows that chemistry is unpredictable everywhere. Open feeds then concentrate attention, so in a market with about 30% women, women are flooded and men go unseen.

**The convention challenged (S-23).** "Match, chat, then maybe meet" becomes **"meet, then match, and only if both want to"**.

---

## 2. Target audience

**Beachhead.** Single members of the eLitmus 2020–23 cohort in Bengaluru who want a serious relationship and are open to meeting at a small hosted table. The cohort is an opportunity, not a reachable list. Its size says nothing about how many people are reachable, single, eligible, willing or local (Q-04), and using it at all needs eLitmus's authorisation (§11).

| Sub-segment | Why they matter | Design consequence |
|---|---|---|
| Women in the cohort (the short side, about 30% assumed) | Their participation caps everyone's outcomes (§4.6) | Designed around their safety and effort first: no inbox, no photos, no contact without a mutual pick |
| Men in the cohort (the long side) | The majority, and the most frustrated by apps | A transparent, fair path to a seat: queue position and reason shown. **No guarantee**: at 30% women and 50% weekly participation, the expected wait is about 4.7 weeks between seats (§4.6) |
| Members seeking someone of the same gender | They need discretion and enough density | The seating rule supports them. Same-gender tables are opt-in, because a table's make-up can reveal preferences. At pilot density they would rarely form (§4.6), so the pilot does not promise them and says so on their waitlist |
| Hesitant or introverted members | Many people find meeting strangers hard | One low-pressure format: a short daytime or early-evening café table with a host, a fixed end time and conversation cards, no rejection signal and an easy exit |

**Not for:** people looking for casual hook-ups, anyone under 18, or people who want to browse profiles. Friendship-seekers are not served in the MVP; the friends path is deferred (§9).

---

## 3. Value proposition

| For | Promise | Why it is credible |
|---|---|---|
| Women | Meet real people in a public, hosted setting, with no inbox to manage and no photos to be judged on. Nobody can contact you unless you both chose each other | Enforced by the consent rules (§4.4) and tested by AC-T4 |
| Men | A fair, explained place in the queue and a seat in turn, where you are met as a person rather than a thumbnail | The queue rule (§4.6). Waits depend on women's participation and are estimated, not promised |
| Both | A short evening with up to five people from your world, and a private, no-rejection way to say "I'd like to see you again" | Private picks with mutual-only reveal (§4.4) |
| eLitmus | A test of whether the cohort will pay for real-world connection, run as a separate service with a hard wall between dating and hiring data | Conditional on eLitmus's agreement (§11); IR-19, IR-20 |
| Venues | Booked tables on slow weeknights | Hypothesis for the pilot |

---

## 4. The solution

### 4.1 The core loop

1. **Request a seat.** Choose an upcoming table (a time slot, an area and the conversation language). The pilot runs in English. Requesting is free.
2. **Get a seat offer.** Two days before, seating runs (§4.6). If you are seated you have 12 hours to confirm. Your first table uses a free credit. After that, a seat costs about ₹299, paid through a clearly labelled checkout, which is simulated in the demo (§4.7). If you are not seated, you see your queue position and the reason.
3. **See your table.** One day before, the reveal shows your tablemates' first names, age bands and the one line each chose to share, plus the venue. There are no photos, surnames, employers or contact details.
4. **Meet.** The host checks you in. The table lasts about 90 minutes, with optional conversation cards.
5. **Pick privately.** Within 24 hours of the end, mark up to two tablemates "See again". Nobody sees your picks.
6. **Results.** When the window closes, every mutual pick becomes a **match**, and only then can the two people exchange messages. One-sided picks are deleted, and nothing is shown to anyone about them.

### 4.2 The rules that make it work

| Rule | What it does | Evidence or reason |
|---|---|---|
| A small table where everyone has at least two reciprocal candidates; balanced tables preferred | Exposure is allocated rather than left to an open feed | [W45, W48]; E1 |
| Seating by hard constraints and waiting time only. No compatibility score is shown | Avoids promising prediction the evidence does not support | [W47, W49] |
| A transparent queue: longest wait first, stable tie-break, position and reason shown. No paid priority, no referral priority, no guarantee | Fairness and honesty for the long side | E1; FR-MON-08 |
| At most two "See again" picks per table, private, revealed only if mutual, at window close | Interest means something; nobody receives a rejection | [W46, W50]. Lee and Niederle studied scarce signals *before* dates, so this is an analogy |
| No private contact unless two checked-in tablemates picked each other. No group chat | The core difference from Timeleft (§6) | HD-16 |
| No photos anywhere; area-level location only | People see each other in person; removes photo moderation and leak risk. It does not remove text impersonation or coercion (§4.9) | PD-07, PD-12 |
| Cancellation is free until the reveal, 24 hours before. After that, and for no-shows, nothing is restored | Keeps tables viable; the cutoff coincides with the reveal, so nobody sees a table and then drops it for free | [W32]; E3 |
| One low-pressure format: a café table, about 90 minutes, a host, a fixed end time, conversation cards | Lowers the barrier for hesitant members | [W68, W70, W72] (vendor evidence) |

### 4.3 What an evaluator sees in three minutes

1. **The landing page.** It shows:
   - the problem in two lines and "meet first, match only if both want to";
   - a clear notice: "Synthetic demo. Everyone here is fictional. No real sign-up, email, payment or venue";
   - the published demo logins and a **Try as Priya** button.
2. **Priya's home.** It shows:
   - a confirmed seat at Saturday's table at a fictional Indiranagar café;
   - the queue explanation;
   - stage controls: **Skip to the reveal**, **Skip to after the table**.
3. **The reveal.** Five tablemates, each with a first name, an age band and one line, with no photos.
4. **Picks.** Mark up to two people "See again", with a note that nobody will see these picks unless they are mutual.
5. **Results.** "It's mutual with Arjun", and messages open. A one-sided pick shows nothing at all. The evaluator can switch to Arjun to see the other side, or open the moderator persona.

Everything happens in the evaluator's own sandbox. Another evaluator using the same login gets their own (§4.8).

### 4.4 Consent and visibility

**Pick truth table.** These are the only outcomes. "Both" means both people are checked-in attendees of the same table, and the picks were made inside the window.

| A's pick for B | B's pick for A | What A sees | What B sees | What is stored after the window closes |
|---|---|---|---|---|
| See again | See again | A match with B; messages unlocked | A match with A; messages unlocked | The match only |
| See again | none | Nothing about B | Nothing about A | Nothing; A's pick is deleted |
| none | See again | Nothing about B | Nothing about A | Nothing; B's pick is deleted |
| none | none | Nothing | Nothing | Nothing |

**Conditions that are tested** (AC-T4):

- Only checked-in attendees can pick or be picked.
- At most two picks per table. Picks can be changed until the window closes and are refused after it.
- Repeating a request has no further effect, and each pair gets exactly one match.
- A block by either person before the close voids any pick between them.
- A block or unmatch after a match ends it for both. Messages are hidden from both, and the other person sees only "this connection has ended".
- A report implies a block.
- No one, including moderators and admins, can read anyone's picks.
- Only aggregate counts are kept, for pilot metrics.

**What each role can see.**

| Data | The member | A confirmed tablemate (reveal to window close) | A match | Anyone else | Host (launch) | Moderator |
|---|---|---|---|---|---|---|
| First name, age band, chosen line | Yes | Yes | Yes | No | First name, for check-in | Only within a report |
| Exact age, gender, who they seek, area | Yes | No | No | No | No | Only if needed for a report |
| Picks | Their own | No | No (only that a match exists) | No | No | No |
| Messages | Their own threads | No | Their shared thread | No | No | Only messages attached to a report |
| Venue and table time | After confirming: the time; from the reveal: the venue | — | — | No | Yes | No |

In the demo, an evaluator sees these views for whichever persona they are using, and only inside their own sandbox. After the window closes, tablemates with no match disappear from a member's view.

### 4.5 Table lifecycle and timings

| Stage | When (real time) | What happens |
|---|---|---|
| Requested | Any time until seating | The member asked for a seat at this table slot |
| Seating | Start minus 48 hours | The allocator runs (§4.6). Seated members get a seat offer, a hold that lasts 12 hours |
| Confirmed | Within the 12-hour hold | By free credit or simulated payment (§4.7). Unconfirmed holds expire and seats are refilled from the waitlist |
| Reveal and cutoff | Start minus 24 hours | Tablemates' previews and the venue are shown. Free cancellation ends |
| At the table | Start to start plus about 90 minutes | Check-in by host code (simulated in the demo); conversation cards |
| Picks open | Until 24 hours after the end | Private picks |
| Results | Window close | Mutual picks become matches; one-sided picks are deleted |

In the demo, each sandbox has its own clock. "Skip to…" controls jump between stages without affecting anyone else (E2).

### 4.6 Seating and the queue

**Hard constraints.** A table that breaks any of these is never formed (E1 fixtures and random pools).

| ID | Constraint |
|---|---|
| H1 | 4–6 members. Each is active, 18 or older, and has chosen this slot, area and language |
| H2 | No blocked pair, in either direction. No pair who have shared a table before. No reporter–subject pair |
| H3 | Every member has at least **two reciprocal candidates** at the table: people whose gender each seeks and whose age each accepts, in both directions |
| H4 | A table whose members all share one gender needs every member's opt-in, because its make-up would let tablemates infer each other's preferences |

**Soft preferences.**

- Longest wait first. Wait means weeks since the member's last seat or since they joined.
- Ties are broken by a stable hash of the member and the event, never by sign-up order, payment or referrals.
- A balanced table of six (everyone with at least three candidates) is preferred over smaller or less balanced tables.

**After cancellations.**

1. Refill from the waitlist in queue order.
2. Otherwise, keep a smaller table if it is still valid.
3. Otherwise, cancel the table, restore everyone's credit or payment, and keep their queue priority.

**What members see when not seated.** Their queue position and one of these reasons:

- "others with the same preferences have waited longer";
- "no table fits everyone's stated preferences this week";
- "not enough members yet who match your preferences in this area";
- "you didn't choose this slot or area".

**What to expect. These are estimates, not promises.**

- In a two-sided pool with women's share f and weekly participation a, the long side is seated at most f·a/(1−f) of the weeks.
  - At f = 30% and a = 50%: about 21% of weeks, so one seat every 4.7 weeks.
  - At f = 40%: about every 3 weeks.
  - At f = 20%: about every 8 weeks.
- In the E1 simulation (200 members, 30% women, 50% participation, 10% cancellations, 85% show-up), men at mixed tables averaged 4.8 weeks between seats and women 2.5.
  - About 1 table in 10 was cancelled after cancellations.
  - 75% of tables still gave every attendee two candidates after no-shows.
  - Women seeking women were almost never seated (about 95 weeks between seats).
- **So the pilot runs mixed tables, does not claim full inclusion, and opens same-gender tables only when enough members have opted in.** A broader launch needs eligibility rules designed with those communities, and density.

### 4.7 Booking, credits and simulated payment

| Event | Rule |
|---|---|
| Seat offer | A 12-hour hold. Capacity counts holds plus confirmed seats, and is never exceeded (E3: 20 of 20 races exactly full) |
| Confirm with the free credit | One free first-table credit per member, consumed once |
| Confirm by payment | ₹299, shown with what it covers before confirming: the seat, the host and the table booking. Food and drinks are bought separately at the venue. GST is included, at an assumed 18%. In the demo, the checkout is visibly labelled "Simulated payment: no money moves" and has no card or bank fields |
| Retries and duplicates | Holds, payments and callbacks are idempotent. A duplicate success is refunded |
| Payment success after the hold expired | Never confirms a seat; refunded (simulated) exactly once |
| Member cancels before the reveal (24 hours before) | The credit is restored, or the payment refunded, exactly once |
| Member cancels after the reveal, or does not turn up | Nothing is restored |
| Safety exception | A member who blocks a tablemate after the reveal is released at no cost. The table is re-validated or refilled, and the blocked person is not told why |
| Platform cancellation (venue cancels, or the table can no longer be valid) | Every confirmed seat is restored or refunded. Holds are released. Queue priority is kept |
| What money never buys | Queue position, visibility, picks or any safety exception (FR-MON-08) |

E3 checked these rules under races, replays, late callbacks and cancellations across 120,000 random operations, with no violations. A deliberately broken variant did violate them. The 12-hour hold and the 24-hour cutoff are assumptions for owners and members to test.

### 4.8 The public demo boundary

The brief asks for a live URL with "some user ids and passwords so that we can play around with the app" (S-32). Its form has no field for them and warns against sending passwords through Google Forms (F-11; E0). The demo is therefore **synthetic-only**:

- **Entry.** Published synthetic demo logins (for example, a user ID such as `priya.demo`) appear on the landing page and in the README, and can be added to the form's hosting-link answer. One-click buttons do the same. Each login creates a **new private sandbox**: a seeded synthetic world of about 20 members, fictional venues and tables, with its own clock. Many evaluators can use the same login at once without seeing each other (E2: 20 concurrent logins gave 20 isolated sandboxes).
- **Inside a sandbox.**
  - Stage controls, reset, and "delete this sandbox".
  - A persona switcher (Priya, Arjun, the moderator), so one person can see both sides.
  - Optionally (S1), a single-use pair link that lets a second browser join as the other persona.
  - Sandboxes expire after 7 days without use, and their data is deleted then (an assumption for E4 to confirm).
- **Never in the public demo:**
  - real sign-up or account recovery;
  - outbound email or SMS;
  - real payments, payment-provider test mode, card fields;
  - real venues or real eLitmus data;
  - any global reset or admin action reachable from the web.
- **Labels.** "Verified cohort member (simulated)". The footer says this is "a concept built for the eLitmus assignment, not an eLitmus service". No eLitmus logo is used.
- **Data.** The demo holds only what an evaluator types into their own sandbox, plus the host's technical logs. Both are described in a short privacy notice shown before the first interaction. Visitors are told not to enter real personal information.
- **Launch is different.** Real sign-up with verification, age assurance, email, payments, venues and hosts are launch requirements (class D in REQUIREMENTS.md Appendix G). Each has its own gate (E5–E7 in the review plan).

### 4.9 Safety and reports

- **Block** from any screen. It takes effect at once: no future seating together, matches ended, messages hidden for both, and no notification beyond "this connection has ended".
- **Report** a shared line, a message or in-person conduct (from the results screen), under a category.
  - The reporter and the subject are never seated together again.
  - Reports go to a queue ordered by severity, and a person reviews them.
  - Decisions can be appealed.
  - Misusing reports, for example to retaliate, is itself reviewable.
- **Interim restriction by severity, not by count.** For high-severity categories, the reported content is hidden and the account is restricted from new seats and messages within a minute, pending review. These categories are:
  - sexual content or harassment;
  - impersonation;
  - threats or imminent danger;
  - a suspected minor.

  A number of reports alone never triggers a hold.
- **No false promises.** The product says that a person reviews reports, and gives a review target (launch: within 24 hours). It never claims 24/7 staff. The safety centre and the table stage show the emergency number 112.
- **Legal timings for a real launch** (LR-07; MeitY's FAQ on the 2026 amendment [W81]):
  - **2 hours** for complaints about content that exposes a person's private areas, shows nudity or sexual acts, or impersonates someone (including morphed images). The automatic interim restriction is how a solo operator meets this window for those categories.
  - **36 hours** for specified Rule 3(1)(b) grievances.
  - **7 days** for general grievances.
  - **3 hours** for court or government orders. This needs a reachable grievance officer, which is a launch staffing requirement that the demo does not meet.
- **In person (launch).** Every table needs:
  - a host;
  - a public venue;
  - an incident and escalation plan;
  - a safe-exit option;
  - a venue agreement;
  - age and alcohol rules;
  - refunds.

  LR-20 holds the launch checklist.
- **In the demo,** the moderator persona acts only inside its own sandbox (E2).

---

## 5. Evidence for this direction

| Claim | Evidence | Grade |
|---|---|---|
| The problems are real for this population | PRODUCT_RESEARCH.md §4.3; mostly vendor surveys and proxies, not cohort data | C mostly, some A and B |
| Pre-meeting traits predict pair attraction poorly | [W47, W49], bounded to the datasets studied | A |
| Restricting and allocating exposure helps in unbalanced markets | [W45] (theory under model assumptions); toy models | A, SIM |
| Scarce, mutual signals raise acceptance | [W46] (signals before dates, an analogy) | A |
| People pay for stranger and singles tables, including in Bengaluru | [W29, W33, W34, W35, W66]. These are asking prices on listings, not completed purchases or repeat demand | A, D |
| The closest competitor already runs much of the format | [W76–W80] (Timeleft, verified 30 Nov 2026) | A |
| The seating, isolation and booking rules are computable and testable | E1, E2 and E3 probes (synthetic; not the product) | Probe |
| The ranking survives correlated uncertainty | SOLUTION_EVALUATION.md §12.2: D2-lite first in 77% of correlated draws, and ahead of D1 in 80% | Analysis |
| **Women in this cohort will come to small tables** | No direct evidence | **Hypothesis H3** |
| **They will pay after the free table** | Local asking prices only | **Hypothesis H4** |

---

## 6. Differentiation

### 6.1 Against the closest alternatives

Only claims supported by the sources are filled in. "Not stated" means the sources checked did not say.

| | Tinder, Hinge | Timeleft (verified 30 Nov 2026) | Bengaluru stranger and singles tables | **Tablemates** |
|---|---|---|---|---|
| Where people first meet | Profiles, then chat | A table; singles dinners and drinks in some cities, with singles coffee "still a small test" [W77] | Group dinners [W33, W34]; a singles-only table [W66] | **A hosted café table of six** |
| Balance | Market-driven | Groups balanced by gender and age [W77] | Claimed by some organisers [W35] | **Reciprocal candidates for everyone, balance preferred; transparent queue for the long side** |
| Before meeting | Chat | No one-to-one messages before meeting [W76, W77]; an event group chat opens 30 minutes before [W76] | Not stated | **No messages at all before meeting; preview only** |
| Who is there | Anyone; Hinge India adds Face Check [W21] | Phone verification at sign-up [W76] | Not stated | **Cohort-verified, if eLitmus agrees (simulated in the demo)** |
| After the table | Chat | Its help centre says everyone at an event is connected automatically [W80]; its how-it-works page says members choose whom to stay connected with [W76]. The event group chat stays open afterwards [W76]. Connections can be invited to your next booking [W76, W79] | Nothing structured | **No contact of any kind unless both privately picked each other; nothing shown for one-sided interest** |
| Safety | Reporting and blocking | Block or report; reported or blocked people are never placed with you again; messages are checked automatically [W76, W77] | Not stated | Block and report; never seated together again; interim restriction by severity; review and appeal |
| Bengaluru today | Yes | Wednesday dinners at ₹709; no singles events on its Bengaluru page [W78] | Yes | Pilot, conditional |
| Money | Subscriptions and add-ons | Membership or a one-time ticket [W77] | Tickets of ₹199–1,299 | **Pay per seat after a free first table; nothing else for sale** |

### 6.2 What is genuinely ours, and what is not

**Not new:** dinner or coffee with strangers; tables of about six; singles-only tables; gender balance; prompts or cards; inviting people you met to a later table; phone or other verification. Timeleft does most of these at scale, and Bengaluru organisers run singles tables. We say so openly, in the README and in the interview.

**Ours, and testable:**

1. **Consent-first follow-up.** After a table there is no group chat, no automatic connection, and no way to reach a tablemate unless both privately chose each other. One-sided interest is never shown and is deleted. This is the sharpest difference from Timeleft's connection model, under either of its own descriptions.
2. **Explained, fair allocation.** Seats go by waiting time under reciprocal preferences. Members see their position and the reason, and money, referrals and sign-up order never move anyone up.
3. **A cohort-verified community.** This is conditional. It exists only if eLitmus agrees, and it proves cohort membership, not identity, age or a clean record (§11).
4. **Aligned incentives.** Members pay only for a seat, never for visibility.

Each of these is a narrow, honest claim, not a moat. Timeleft could copy items 1 and 2 quickly, and the analysis assumes it might (SOLUTION_EVALUATION.md §12.2, factor F2).

### 6.3 How the difference is tested

Instead of a recall quiz alone, an evaluator script runs five scenarios in one sandbox (AC-T9):

1. An attended table.
2. A one-sided pick.
3. A pick that was not returned.
4. A mutual pick.
5. A long wait.

It shows that one-sided interest reveals nothing and allows no contact, that a mutual pick unlocks messages exactly once, that the queue explains the wait, and that paying changes nothing about seating. A short perception check with three people who know Tinder or Hinge is kept as a secondary signal.

---

## 7. Core user journeys

| Journey | Steps | Requirements |
|---|---|---|
| J1 Evaluator entry | Landing → read the demo notice → sign in with a published demo login or one click → a new sandbox opens as Priya | ER-10, ER-11, IR-03, FR-DEM-01, FR-DEM-07, FR-DEM-09 |
| J2 Request and confirm a seat | Choose a table slot and area → request → skip to seating → seat offer (12-hour hold) → confirm with the free credit, or with a simulated ₹299 payment after seeing the terms → or see queue position and reason | FR-EVT-02, FR-EVT-03, FR-MON-01–05, FR-MON-07 |
| J3 Reveal and table | Skip to the reveal → tablemates' previews and the fictional venue → safety tips → simulated check-in → conversation cards | FR-EVT-06, FR-EVT-07, SEC-20, FR-SAF-06 |
| J4 Picks and results | Mark up to two "See again" → skip to window close → a match with messages, or nothing for one-sided interest → message, unmatch or block | FR-EVT-08, FR-MAT-03–05, FR-MSG-01–03, FR-MSG-07 |
| J5 Safety | Block from any screen; report a line, message or in-person conduct by category → interim restriction for high severity → moderator review → decision and appeal | FR-SAF-01–04, FR-SAF-09, FR-SAF-11 |
| J6 Both sides and the moderator | Switch to Arjun to see the other side → or open a pair link in a second browser (S1) → switch to the moderator to see the sandbox's report queue | FR-DEM-02, FR-ACC-07, SEC-09 |
| J7 A real member (launch only; not built) | Cohort invitation → sign-up with verification → age assurance → notices and consents → preferences → request a seat. It stays out of the demo until E5 and the launch approvals | FR-ACC-01, FR-ELG-01–04, IR-20 |

---

## 8. MVP scope

The MVP is what ships by the target date. It is sized to fit 42 hours with about 20% contingency (SOLUTION_EVALUATION.md §12.5; owner approval AP-2). Hours are Claude's capability sizing, not the owner's estimate.

| ID | Capability (MUST) | Hours (low–high) | Requirements | Evidence |
|---|---|---|---|---|
| M1 | Sandbox entry: published demo logins, one-click entry, a new seeded synthetic world per login, sandbox clock, reset and delete, persona switcher | 3.0–4.5 | ER-10, ER-11, IR-01–04, FR-DEM-01–07, FR-DEM-09 | E2 |
| M2 | Booking and entitlements: request, hold, free credit, labelled simulated checkout, member and platform cancellation, safety exception | 4.0–6.0 | FR-EVT-02, FR-MON-01–05, FR-MON-07, FR-MON-08 | E3 |
| M3 | Seating with the hard constraints, queue order, reason codes and position | 2.5–4.0 | FR-EVT-03, FR-EVT-05, IR-28 | E1 |
| M4 | Reveal and attendance: previews, fictional venue, simulated check-in | 1.5–2.5 | FR-EVT-06, FR-EVT-07, SEC-20 | — |
| M5 | Private picks and results at window close; one-sided picks deleted | 2.0–3.0 | FR-EVT-08, FR-MAT-03, FR-MAT-04 | — |
| M6 | Matches with minimal text messages (refresh or polling); unmatch and block revoke access | 2.0–3.0 | FR-MSG-01–03, FR-MSG-07, FR-MAT-05 | — |
| M7 | Report and block; moderator persona with a severity queue, hide and restore, scoped to its sandbox | 1.5–2.5 | FR-SAF-01–04, FR-SAF-11, SEC-09, SEC-10 | E2 |
| M8 | Public pages: demo notice, privacy notice, how it works, business model, safety centre; responsive; basic accessibility | 1.5–2.5 | IR-05, FR-GRO-01, FR-PRV-04, FR-SAF-06, NFR-USE-02 | — |
| M9 | Automated checks: booking race, consent truth table, cross-sandbox and role refusals | 2.5–3.5 | NFR-QA-01, SEC-03, AC-T2–AC-T6 | E1–E3 |
| M10 | Free-host deployment, E4 checks and a smoke test | 2.0–3.0 | ER-10, NFR-AVL-01–05 | E4 (not run) |
| M11 | Repository and submission: README with run steps and demo logins, third-party list, AI-use note, form answers in the owner's words, journey log | 2.0–3.0 | ER-12–ER-16, IR-12, NFR-MNT-01, NFR-MNT-04 | — |
| M12 | Architecture decisions and the Gate A revalidation follow-up | 1.5–2.5 | — | — |
| | **Total** | **26–40 (midpoint 33)** | | |

**SHOULD, cut first, in this order, if work runs behind:**

1. S1, the pair link for two browsers (0.5–1 h).
2. S2, an in-sandbox sign-up walkthrough with a simulated cohort check (1–1.5 h).
3. S3, a late-payment demonstration control (0.5–1 h).

**If the must-list itself overruns,** these fallbacks keep the loop working:

- C1: replace free-text messages with a structured second-meet proposal (saves about 1 h).
- C2: limit moderator actions to hide only (saves about 0.5 h).

None of these cuts touches booking correctness, isolation, authorisation, report and block, honest labels or deployment reliability.

---

## 9. Explicit non-goals

| Not building | Why |
|---|---|
| A swipe feed, profile browsing or likes | It is the convention being challenged (S-23) |
| A friends path, a second format (dinner, coffee for four), "bring a friend", a four-seat pack | Deferred for scope (F03) and consent clarity (F04); reconsider after the pilot |
| Real sign-up, email, account recovery or payment-provider test mode in the public demo | The synthetic-only boundary (§4.8, AP-3); each would need its own proof (E5, E6) |
| An admin console, a metrics dashboard, analytics, a scheduler | Launch tooling. Synthetic events never count as adoption |
| An employer avoid-list or any employer or college fields | Data minimisation; free cancellation and blocking cover the case (F05) |
| Referral queue credit, employer-sponsored tables | Fairness and the risk of disclosing participation (F13) |
| Photos of any kind | People meet in person; removes moderation and leak risk (PD-07) |
| AI matchmaking or AI-written messages; a compatibility score | No evidence for prediction [W47, W49]; free-tier terms [W61] |
| GPS location, maps or distance | Area clusters are enough (PD-12) |
| Group chat before or after the table | It would undo consent-first follow-up (§6.2) |
| Real eLitmus data, sign-in or branding | Needs eLitmus's agreement (OOS-03) |
| Native apps | A web app (S-30); a PWA can come later |
| Selling food or alcohol | Venues handle their own orders |

---

## 10. Business model

**Answer to form question 8 ("users do not want to pay").** Members do not pay for features. Everything that makes the product useful is free: the queue, the first table, picks, matches, messages and safety tools. They pay only for something people already pay for in the city, a seat at an organised table, and only after a free first one.

| What | Price | Status |
|---|---|---|
| First table | Free | Proposed (PD-13) |
| Further seats | About ₹299 each, GST included, for the seat only (food and drinks are paid to the venue) | A placeholder at the low end of local asking prices [W33, W34, W66]; tested by H4 |
| Venue fee or labelled sponsored tables | To be negotiated | Hypotheses, conditional on venues agreeing |
| **Never sold** | Queue position, visibility, picks, safety exceptions, member data | Proposed (FR-MON-08) |

**Unit economics** (`experiments/gateA/stress_economics.py`). The assumptions are an 18% GST included in the price and a 2% gateway fee on the gross. Each paid seat contributes **₹247.41** before table costs.

| Paid seats at a table | Host and operations cost ₹300 | ₹900 | ₹1,200 |
|---|---|---|---|
| 0 | −₹300 | −₹900 | −₹1,200 |
| 1 | −₹53 | −₹653 | −₹953 |
| 2 | ₹195 | −₹405 | −₹705 |
| 3 | ₹442 | −₹158 | −₹458 |
| 4 | ₹690 | ₹90 | −₹210 |
| 5 | ₹937 | ₹337 | ₹37 |
| 6 | ₹1,184 | ₹584 | ₹284 |
| **Break-even** | **2 paid seats** | **4** | **5** |

**Pilot cost.** With every seat free, 10 tables a week cost ₹3,000 a week at ₹300 a table, or ₹9,000–12,000 at ₹900–1,200. With half the seats free, the same pilot contributes about +₹4,400 a week at ₹300, but loses about ₹1,600 a week at ₹900 and ₹4,600 at ₹1,200. **The first-free policy is a real cost, not "zero cost to serve".**

**What it could earn.** Every input is an assumption. The figures are a 12-month steady-state run-rate, **not year-one revenue**, and the contribution is **before fixed costs**: acquisition, venues, hosts, moderation, insurance, legal and infrastructure.

| Scenario (members, active share, tables a month, paid share) | Tables a month: v0.1 uncapped | Tables a month: capped by women's seats at 30% women, 10% of tables cancelled | Gross a year (capped) | Contribution a year at ₹300 per table | Contribution a year at ₹900 per table |
|---|---|---|---|---|---|
| Low (6,000; 25%; 1.2; 70%) | 300 | 162 | ₹24 lakh | ₹14 lakh | ₹3 lakh |
| Base (15,000; 30%; 1.5; 80%) | 1,125 | 608 | ₹1.05 crore | ₹65 lakh | ₹21 lakh |
| High (30,000; 35%; 2.0; 85%) | 3,500 | 1,890 | ₹3.46 crore | ₹2.18 crore | ₹82 lakh |

v0.1's Base figure (₹1.9 crore gross, ₹1.2 crore contribution) assumed tables could absorb all demand. At 30% women, the women's-seat cap alone limits balanced tables to 60% of that. With 10% of tables cancelled, the figure is about 54%. At 26% or 40% women, the Base case gives 526 or 810 tables a month.

**Honest reading.** Even the uncapped high case is small next to Aisle's ₹13 crore a quarter [W25]. This is a capital-light test of whether the cohort will pay for real-world connection. The levers that matter are women's participation, repeat attendance, host cost and the paid share. Willingness to pay is untested (H4).

---

## 11. Go-to-market and growth

**Answer to form question 7.**

| Phase | When | What | Gate to the next phase |
|---|---|---|---|
| 0. Submission | Now to 6 Dec | A working synthetic demo, and this plan | Owner decides |
| 1. Authorisation | After submission | eLitmus decides whether to allow a consent-first channel and cohort verification. A legal and operator review covers DPDP roles, IT Rules duties, venue liability and host training | All launch gates in REQUIREMENTS.md class D |
| 2. Pilot | 6 weeks of tables, plus 30 days of follow-up | Bengaluru, one or two clusters, two time slots a week, about 10 tables a week, 3–4 partner cafés | H1–H7 (§12.2), read on their stated cohorts and windows |
| 3. City scale-up | 2–3 months | More clusters and slots; a second format if hesitancy data supports it | Positive contribution per table after host costs; safety guardrails held |
| 4. Other IT hubs | Later | Only if the cohort channel works and density can be rebuilt city by city | Brand and data review with eLitmus |

**Acquisition channels.**

1. **eLitmus, consent first (hypothetical until eLitmus agrees).**
   - A single, opt-in invitation sent by eLitmus, separate from any hiring communication.
   - The dating service never receives candidate data, scores or contacts.
   - No recruiter or employer ever sees who joined.
   - A work email does not count as cohort verification.
2. **If eLitmus says no,** the cohort advantage disappears. The fallback is an open opt-in community in Bengaluru (cafés, meet-ups and alumni groups, through public sign-up and venue partners) with ordinary verification. SOLUTION_EVALUATION.md §12.2 shows the ranking holds even when refusal is likely, but the commercial case weakens.
3. **Venues** promote the tables.
4. **Stories, with consent**, about couples who met at a table.

Referrals can be invitations, but they earn no queue priority and must not pressure anyone.

**Density rule.** A time slot opens in a cluster only when at least three valid tables can be formed. Otherwise members are offered the nearest alternative and told why (FR-MAT-06).

**Pilot sizing.** Ten tables a week need 30 women's seats a week. If women come every other week, that is about 60 active women. At 30% women, about 140 men share the other 30 seats, each seated about every 4.7 weeks. **Women's participation is the first growth priority (H3).**

**Scaling (IR-18).** The v0.1 claim that "pairing a million members takes seconds" referred to sampled one-to-one greedy pairing. It said nothing about constrained table allocation. E1 shows that the reference seating search is correct but needs smarter pruning or a solver at pilot scale, which is an architecture choice. Operations scale with tables: venues, hosts and moderation. Those are the real costs the pilot must measure.

---

## 12. Success metrics and acceptance criteria

### 12.1 Metrics (launch; synthetic or demo events never count)

| Type | Metric | Definition and denominator |
|---|---|---|
| **North star** | Confirmed second meetings per 100 attendees | Matches in which both members confirm they met again within 21 days of the table, per 100 checked-in attendees, for tables in pilot weeks 1–6 |
| Input | Women's share of verified sign-ups | Per channel, weeks 0–6 |
| Input | First-booking rate | Verified members who request a seat within 14 days of verifying |
| Input | Offer acceptance | Seat offers confirmed before the hold expires |
| Input | Show-up | Checked-in seats ÷ confirmed seats; also the share of tables where every attendee kept two candidates |
| Input | Picks rate; mutual matches per table | Attendees with at least one pick; matches ÷ tables held |
| Input | Paid conversion | Members whose first table was in weeks 1–4 who confirm a paid seat within 30 days of it |
| Input | Wait between seats | Median and 90th percentile, by side and table type |
| Guardrail | Safety access and response | The report tool is reachable from every post-table screen; median time to human review; the share of high-severity reports with an interim restriction within a minute |
| Guardrail | Fairness | Women's 30-day return rate compared with men's; the share of members never seated after 8 weeks, with their reasons |
| Guardrail | Money | The share of paid seats refunded or disputed |

The count of reports is **not** a target. Fewer reports can mean worse reporting.

### 12.2 Hypotheses for the pilot

Each takes the form "if we do X, then Y, measured by Z on cohort C within window W, succeeds at N". The pilot needs at least 30 tables and 100 attendees. Results are reported as counts as well as percentages.

| ID | Hypothesis | Measure, cohort and window | Success threshold |
|---|---|---|---|
| H1 | If members meet at a small hosted table, they will want to see someone again | Attendees of tables in weeks 1–6, at window close | At least 60% make one pick or more, **and** at least 25% of tables produce at least one match |
| H2 | If seats are confirmed with a credit or payment and no-shows forfeit, people turn up | Confirmed seats in weeks 1–6 | Show-up of at least 85% |
| H3 | If the product is cohort-verified, photo-free and table-based, women in the cohort will join | Verified sign-ups through the cohort channel, weeks 0–6 | At least 40% women (against about 29–31% in engineering enrolment [W1, W2]) |
| H4 | If the first table is free, people will pay for the next | Members whose first table was in weeks 1–4; 30 days after it (observed until week 8 or later) | At least 30% confirm a paid seat |
| H5 | If the long side is seated by waiting time with reasons shown, it stays | Long-side members of mixed tables who joined in weeks 1–2 | A median wait between seats of 5 weeks or less at the observed women's share, **and** at least 50% still active (booked or waiting) in week 6 |
| H6 | If a mutual pick unlocks messages, people will meet again | Matches from tables in weeks 1–6; 21 days after the table | At least 40% of matches confirm a second meeting (both sides); north star of at least 8 per 100 attendees |
| H7 | If the format is structured and low-pressure, hesitant members still take the first step | Members who answer "yes" to an optional onboarding question, "Do you usually feel nervous meeting new people?", compared with those who answer "no"; first booking within 14 days | The hesitant group's first-booking rate is at least 70% of the other group's, and their post-table comfort rating averages at least 3.5 out of 5 |

The owner decided there would be no user interviews before submission (PD-24, preserved). These hypotheses are therefore tested only in an authorised pilot, never with synthetic data.

### 12.3 Acceptance criteria for the submission

These replace v0.1's AC-T1–AC-T10, with the same IDs. They map to the review's minimal set A1–A8 and to REQUIREMENTS AC-19–AC-28 (REQUIREMENTS_REVISIONS.md RV-41). Each runs against the **deployed product**. The probes E1–E3 show only that the rules are feasible; they do not count as product tests.

| ID | Given / when / then | Review set | Traces |
|---|---|---|---|
| AC-T1 | **Given** three people new to the product, at least one on a phone and one on a laptop, each in a fresh browser, **when** each starts from the interactive landing page using the published demo login, without help, **then** each reaches a mutual result and sends a message within 3 minutes. Pass: all three. Browser, device and time are recorded | A1 | NFR-USE-01, FR-DIFF-03 |
| AC-T2 | **Given** automated tests and a manual check, **when** a persona requests, holds, confirms with the credit or by simulated payment, cancels before and after the reveal, has the platform cancel, retries, and receives a duplicate or late success, **then** capacity is never exceeded, each member has at most one active booking, credits and simulated money are restored exactly once where the rules say so, a late or duplicate success never creates a seat, the price, the meal exclusion and the terms are shown before confirming, the checkout is labelled "simulated" and no card or bank field exists | A2, A6 | FR-EVT-02, FR-MON-02–05, FR-MON-07, SEC-22 |
| AC-T3 | **Given** the E1-style fixtures (a feasible full table, an infeasible pool, a blocked pair, one-directional age, a repeat pair, inactive and under-18 members, a long-side backlog, a single-gender table with and without opt-in, a cancellation) and at least 1,000 random pools of up to 12 members compared with exhaustive search, **when** seating runs, **then** no table breaks H1–H4, nobody is seated twice, every feasible fixture yields its expected table, no pool with a valid table yields none, and every unseated member's reason agrees with the exhaustive answer | A3 | FR-EVT-05, FR-EVT-03 |
| AC-T4 | **Given** automated tests over the interface and the API, **when** each row of the pick truth table and each condition in §4.4 is exercised (non-attendees, a third pick, a pick after the window, a replay, a block before and after a match, a moderator request), **then** only mutual picks create exactly one match at window close, nothing about one-sided picks is visible to anyone before or after the close and none is stored afterwards, previews are visible only to confirmed tablemates between the reveal and the close, and every revoked access fails at once | A4, A5 | FR-EVT-06, FR-EVT-08, FR-MAT-03–05, SEC-03, SEC-21 |
| AC-T5 | **Given** a report in each high-severity category and one ordinary report, **when** each is submitted, **then** the reported content is hidden and the account restricted within 1 minute for high severity only, the two are never seated together again, the report enters the moderator's severity queue in that sandbox only, restore and appeal work, the safety centre shows 112 and a review target rather than a 24/7 claim, and a blocked member cannot read or send through direct API requests | A7 | FR-SAF-01–04, FR-SAF-09, FR-SAF-11, SEC-10 |
| AC-T6 | **Given** the deployed URL, **when** the E2 tests run against it (the same login in two browsers, a cross-sandbox read by id, a clock skip, reset, the moderator's scope, a pair link used once and then reused, a missing or forged session, 20 concurrent logins with the same credentials), **then** every test passes | A1 | IR-03, IR-04, FR-DEM-05, FR-DEM-06, SEC-09 |
| AC-T7 | **Given** the landing page on a 1366 × 768 laptop and a 390 × 844 phone, **when** it loads, **then** the problem, the audience, the difference, the synthetic-demo notice and the demo login are visible without scrolling on the laptop, and within one scroll on the phone | A1, A8 | IR-05, FR-GRO-01, FR-DEM-09 |
| AC-T8 | **Given** a fresh clone and the submission, **when** they are checked, **then**: the README's run steps work and list the demo logins; the third-party inventory and AI-use note are complete; no secret is committed; both links are complete and unshortened; the journey log is dated and true; the privacy and demo notice appears before the first interaction; and "delete this sandbox" removes its data immediately | A8 | ER-10–ER-16, IR-12, IR-16, NFR-MNT-01, NFR-MNT-04, FR-PRV-03 |
| AC-T9 | **Given** the five-scenario evaluator script in §6.3, **when** it is run in one sandbox, **then** each scenario behaves as stated. **Secondary:** given three people who know Tinder or Hinge and use a persona for 3 minutes, at least two of the three name the private mutual reveal or the no-contact-without-mutual rule unprompted | A5 | ER-05, ER-07, AC-12 |
| AC-T10 | **Given** the deployed URL on three separate days in the evaluation window, **when** it is opened in a fresh laptop browser after at least 30 minutes idle and again warm, **then** the warm landing page is interactive within 3 s, and the cold start is measured and logged. If a cold start exceeds 15 s, a different host is chosen or the landing page discloses the wait. A documented restore procedure is rehearsed. There is monitoring, not an uptime guarantee | A8 | NFR-AVL-01–05, NFR-PERF-02 |

---

## 13. Technical and operational feasibility

**Build.** The three riskiest rules were proved feasible on synthetic data in small, disposable probes (`experiments/gateA/README.md`):

- seating and the queue (E1);
- sandbox isolation with shared demo logins (E2);
- booking and simulated-payment conservation (E3).

The source register was verified against the real brief and form (E0).

**Not yet proved.** E4, ₹0 hosting with external access, idle and restore, has not been run. It needs a host choice and the owner's free accounts, and it must pass before the architecture is approved. No stack has been chosen (PD-22 revised).

**Conceptual data** (no schema implied):

- sandboxes;
- synthetic members with preferences and preview lines;
- venues and events;
- requests, holds and bookings;
- credits and simulated payments;
- tables and seats;
- attendance;
- picks, which exist only until the window closes;
- matches and messages;
- blocks and reports;
- moderation actions;
- an audit log.

**Operations (launch, not the demo).**

- Partner cafés.
- A host for each table.
- A reachable grievance officer.
- Human review of reports.
- Refunds and complaints.
- Legal and operator review.

These are the real costs and risks, and the pilot exists to measure them.

---

## 14. Assumptions, risks and limitations

**Key assumptions.** Each is to be tested. IDs come from REQUIREMENTS.md or are proposed in REQUIREMENTS_REVISIONS.md.

| Assumption | Test |
|---|---|
| About 30% of the cohort's members are women (ASM-05) | eLitmus data (Q-04); sign-up mix (H3) |
| Women in the cohort will attend small tables with strangers from the cohort | H3, H7 |
| About ₹299 a seat is acceptable after a free first table | Local asking prices; H4 |
| Cafés will host weeknight and weekend tables at no fee to the platform (ASM-18); hosts can be found (ASM-19) | Venue conversations; pilot |
| Host and operations cost about ₹300 a table | Pilot; at ₹900, four paid seats are needed to break even |
| Behaviour: 50% weekly participation, 10% cancellation, 85% show-up (ASM-22, proposed) | Pilot; E1 shows the consequences |
| eLitmus will allow a consent-first invitation and cohort verification (ASM-11, ASM-17) | Q-03 |

**Top risks** (the register is in SOLUTION_EVALUATION.md §8 and §12.7):

- seen as a copy of Timeleft (R1);
- scope overrun (R3);
- a free tier failing during evaluation (R4);
- men's waiting times (R5);
- safety at real tables (R7);
- untested hypotheses (R14);
- hesitant members never booking (R15);
- Timeleft launching singles tables in Bengaluru (R16);
- eLitmus refusing the channel (R17);
- same-gender members left waiting (R18).

**Limitations, stated openly.**

- There is no first-hand user research. All user evidence is secondary, and mostly from parties with a commercial interest.
- The probes show the rules can be computed and tested, not that people will behave as assumed.
- The demo cannot show the evening itself, only everything around it. The real test needs an authorised pilot.
- The format exists elsewhere. The advantage is narrow: consent-first follow-up, explained allocation, and a cohort channel that is conditional.

---

## 15. Alternatives considered

Six directions were compared in v0.1 (SOLUTION_EVALUATION.md §3–§5). At Gate A they were rescored with v0.1's weights and corrected scores, and with five shared uncertainties sampled together (§12.2 there):

- **D2-lite** scored 3.75 with no shocks and ranked first in **77%** of correlated draws. It beat D1 (weekly curated introductions) in 80% of draws.
- **D2 as originally scoped** scored 3.45 and ranked first in 5%. Its scope does not fit the hours.
- **D1** scored 3.30 and ranked first in 15%. It is the conceptual fallback if the table loop proves unworkable, and is not to be built in parallel.
- **The reviewer's alternative**, a single curated mixer with mutual picks (D7), scored 3.25 and ranked first in 2%. It has the least software, but speed-dating match cards are long established, mingling is harder for hesitant people than a hosted table, and evaluators would see less of a product.
- **D6** (friends-first) still fails the dating-app gate.

---

## 16. Decisions and approvals

**Proposed here:** PD-01–PD-30 in SOLUTION_EVALUATION.md §10, with the Gate A revisions marked.

**Owner decisions already made, and preserved:**

- the owner is Saksham;
- the submission deadline is 7 Dec 2026 (HD-18);
- there are no user interviews before submission (PD-24).

**Approvals needed from the owner.** Record each as accept, modify or reject, with the date and a reason. **Nothing is approved by silence**, and Gate A cannot pass without these.

| ID | Decision | What it covers | Recommendation |
|---|---|---|---|
| AP-1 | Adopt this refined thesis (D2-lite) | The direction (review D-A1); one format (PD-25); date-only consent and the visibility rules (§4.4, D-A4); the seating rule and the honest limit on inclusion (§4.6, D-A5); the go-to-market stance: a consent-first eLitmus channel as a hypothesis only, with no outreach and no candidate data (§11, D-A7) | Accept. It keeps the core idea, fixes the contradictions, and is the option most robust to the shared uncertainties |
| AP-2 | Hours and target | Your realistic hours a day from 30 Nov to 6 Dec. Your own estimate of M1–M12 (Claude's sizing: 26–40 h, midpoint 33 h, against 42 h at 6 h a day). Target 6 Dec with 7 Dec as buffer. The stack is chosen at architecture, with no default (D-A2) | Accept if you have about 6 hours a day. With less, cut S1–S3 and then apply C1–C2 before starting. Below about 5 hours a day, reconsider D1 |
| AP-3 | The public demo boundary | Synthetic-only with a sandbox per login; published synthetic demo logins on the landing page, in the README and in the hosting-link answer; a simulated, labelled cohort badge and checkout; no real sign-up, email, payment or venue (§4.8; D-A3, D-A6, D-A8) | Accept. If you want real sign-up or a payment-provider test mode, E5 or E6 must pass first, and the extra hours come out of contingency |

**Owner action before architecture approval (not a decision):** run E4 on your free accounts. This takes about an hour (`experiments/gateA/README.md`).

**Open questions for eLitmus, not blocking the demo:**

- use of the eLitmus name, a consent-first invitation and cohort verification (Q-03);
- the cohort's gender mix, cities and reachability (Q-04).

---

## Appendix: talking points for form questions 7–9

These are prompts for answers you write in your own words (S-39, HD-19). They are not answers to paste.

**Q7. Go-to-market and scaling.**

- Start where density is possible: one city, one or two clusters, two time slots a week, about 10 tables a week.
- Reach the cohort only through a single opt-in invitation from eLitmus, with no candidate data shared and dating kept apart from hiring. If eLitmus declines, launch as an open opt-in community through cafés and meet-ups.
- Open a slot only when three valid tables can be formed.
- Scale cluster by cluster, gated on show-up, mutual picks, women's participation and safety response.
- Computing is not the constraint. Venues, hosts and moderation are.

**Q8. Monetisation.**

- Nothing useful is behind a paywall.
- People pay about ₹299 for a seat at an organised table, after a free first table. They do not pay for features, visibility or queue position.
- A paid seat contributes about ₹247 after tax and fees, so a table breaks even at two paid seats if hosting costs ₹300, and needs four if it costs ₹900.
- The free first table is a real acquisition cost.
- Venue fees and labelled sponsored tables are later hypotheses.

**Q9. Hypotheses, USPs and why it can win.**

- State the hypotheses H1–H7 with their cohorts and thresholds (§12.2).
- Be candid that stranger and singles tables exist, and that Timeleft does much of this.
- The differences are narrow and testable:
  - no contact of any kind after a table unless both privately chose each other, and nothing shown for one-sided interest;
  - a fair, explained queue that money cannot jump;
  - a cohort-verified community, if eLitmus agrees.
- Established apps optimise profiles inside the same loop. This product starts from the meeting and makes consent the only path to contact.
