# Remediation and findings resolution report: Gate A

| Field | Value |
|---|---|
| Document | REMEDIATION_REPORT.md |
| Date | 30 Nov 2026 |
| Responds to | The independent Gate A review of 30 Nov 2026: PRODUCT_REVIEW.md, REMEDIATION_PLAN.md and VALIDATION_MATRIX.md, preserved in `review/` |
| Baseline reviewed | REQUIREMENTS.md v0.2, with the other documents at v0.1. Preserved at git tag `gateA-reviewed` (commit 6c70756) |
| Revised baseline | REQUIREMENTS.md v0.3; PRODUCT_RESEARCH.md, SOLUTION_EVALUATION.md, PRODUCT_THESIS.md and REQUIREMENTS_REVISIONS.md v0.2; VALIDATION_MATRIX.md v0.2 |
| Owner | Saksham |
| Gate status | **Not passed. This report does not claim a pass.** The revised documents go back to the independent reviewer. Three owner approvals and one owner-run probe (E4) remain |

## 1. Summary

The review's central judgement holds up under independent checking: **keep D2 and narrow it**. Every one of its high findings pointed to a real defect. Two of them, the Timeleft overlap and the schedule, were confirmed with fresh evidence and arithmetic. The others were confirmed by re-reading our own rows.

I did not adopt everything as written:

- A perception check for differentiation is kept as a secondary test (F14).
- An automatic interim restriction is kept for high-severity report categories, because the 2-hour legal window is real (F12).
- The reviewer's alternative direction (a single curated mixer) was evaluated on its merits and not adopted.

| Disposition | Count | Findings |
|---|---:|---|
| Accepted | 13 | F01–F11, F15, F16 |
| Partially accepted | 1 | F14 |
| Rejected with evidence | 0 | — |
| Deferred as a justified non-blocking item (launch gate) | 2 | F12, F13 |
| Unresolved pending evidence or experimentation | 0 | — (the E4 part of F08 is open evidence for an accepted finding; see §3) |
| **Total** | **16** | 0 critical, 8 high, 6 medium, 2 low |

| Closure status | Findings |
|---|---|
| Closed; the reviewer to verify | F01, F09, F10, F11, F14, F15, F16 |
| Corrective work complete; closure waits only on an owner approval | F02 (AP-1), F03 (AP-2), F04 (AP-1), F05 (AP-1), F06 (AP-3), F07 (AP-3) |
| Open: work remaining | F08 (E4 not run, owner action; and AP-3) |
| Deferred to a launch gate (demo-side corrections done) | F12, F13 |

**Still blocking architecture:**

- the three approvals AP-1, AP-2 and AP-3, which together cover F02–F08;
- E4, which blocks approval of the architecture (the host choice), not the start of architectural thinking.

No other blocker remains.

## 2. How each finding was assessed

Each finding was checked against:

- the original brief and form, now captured and verified (E0);
- the explicit requirements;
- the owner's actual decisions: the owner's name, the 7 Dec deadline and no interviews (preserved);
- our research;
- the reasons behind each original decision;
- feasibility;
- the assignment's success criteria.

Evidence came from four kinds of work:

1. **Primary sources re-read.**
   - The brief, through the Google Drive connector.
   - The form, through WebFetch.
   - Five official Timeleft pages: how-it-works, singles, Bengaluru, guest invitations, connections.
   - MeitY's FAQ on the 2026 IT Rules amendment.
   - Supabase's knowledge base on pausing.
   - Two Vercel documentation pages.
2. **New probes**, on synthetic data and executed (records in `experiments/gateA/README.md`):
   - E0, source-register check;
   - E1, seating;
   - E2, sandbox isolation;
   - E3, booking and payment state;
   - stress tests for capacity, no-shows and economics;
   - correlated rescoring;
   - scope arithmetic.
3. **Re-reading our own rows** to confirm each claimed contradiction, for example FR-EVT-08 with EC-45, AC-22 with FR-EVT-06, and FR-EVT-05's employer avoid-list against its tier.
4. **Reproducing the reviewer's figures.** Its capacity formula, its no-show and contribution figures, its two stress vectors for D2 (3.25 and 3.65), and its 5 h 15 min PoC total all reproduced exactly.

Facts, inferences and assumptions are labelled as in the documents. "Executed" means a run with recorded output. E4, E5 and E6 were **not** executed.

## 3. Finding-by-finding dispositions

### F01 · High · Unresolved source

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | The reviewer could not open the brief or the live form, and v0.2's claim that the Doc "matches the attached text" had no stored capture. On 30 Nov the Doc was retrieved through the Drive connector (fileId 1NNrEoA8…; last modified 15 Nov 2026, before this work began) and the form through WebFetch. Both are captured in `sources/`. All 52 quoted S and F statements were found verbatim (`e0_register_check.py`). The 12 paraphrased rows were checked by hand. The register itself needed no correction. Two derivations from it were wrong: (1) ER-02 and ER-03 required in-product acquisition and revenue, but the brief asks for "thinking about getting users to sign up, earning revenue" (S-15, S-16); (2) the brief expects "the url with some user ids and passwords" (S-32), but the form has no such field and warns "Never submit passwords through Google Forms" (F-11). There is no deadline in either source, so the 7 Dec deadline is the owner's |
| Corrective actions | Captures and script added. REQUIREMENTS v0.3: §2 provenance; ER-02 and ER-03 reworded (explain in writing; the in-product parts are derived, IR-06 and IR-08); ER-11's access route (published synthetic demo logins, each opening an isolated sandbox); CON-02 corrected from "expected not to spend" to "not expected to spend"; CON-12, AMB-02 and Q-02 resolved; IR-08 MUST to SHOULD |
| Documents and sections | REQUIREMENTS §2 and §4 (ER-02, ER-03, ER-11), §5 (IR-08), §12 (CON-02, CON-12), §14 (AMB-02), §20 (Q-02); REVISIONS RV-31, RV-32; `sources/`; `experiments/gateA/e0_*` |
| Verification | E0 executed: 52 of 52 quotes found, 0 mismatches. `trace_check.py`: OK |
| Remaining risks | The captures are tool renderings, not byte-exact exports. The G rows rest on the reviewer's direct check of the pasted text |
| Closure | **Closed; the reviewer to verify.** The criteria are met: source captured, each statement compared, mismatches corrected, access route and deadline confirmed, provenance recorded |
| Blocks architecture | No |

### F02 · High · Closest competitor narrows the opportunity

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Verified on Timeleft's official pages on 30 Nov: singles dinners and drinks balanced by gender and age; vetted venues; no one-to-one messages before meeting; phone verification; block and report; an event group chat that stays open afterwards; connections invited to a next booking [W76–W80]. Two official pages disagree about follow-up: "Everyone from your event is connected automatically" [W80] against "choose who from your table to stay connected with" [W76]. Under either, a tablemate can be reached afterwards. Timeleft's Bengaluru page lists only Wednesday dinners at ₹709, with no singles events [W78]. v0.1 was wrong in three places: "mutual Connect chat", "tables reset each week" (O-7), and a differentiation score of 4 |
| Corrective actions | PRODUCT_RESEARCH: finding 6, a rewritten Timeleft row, a new §5.6 feature-by-feature matrix with uncertainty, O-7 downgraded. THESIS v0.2 §6: the overlap stated openly; the claims narrowed to consent-first follow-up (no contact of any kind without a mutual pick; nothing shown for one-sided interest), explained allocation and a conditional cohort; a behaviour-comparison test (AC-T9). EVALUATION §12.2: rescored with five shared uncertainties. D2-lite ranks first in 77% of 50,000 draws and beats D1 in 80% |
| Documents and sections | RESEARCH §1, §5.3, §5.6, §8, §11; THESIS §6, §15; EVALUATION §12.1–§12.3; REVISIONS RV-35, RV-41 |
| Verification | Five WebFetch checks of official pages, two of them re-fetched with verbatim prompts to settle the conflicting wording. `rescore_correlated.py` executed, and it reproduces the reviewer's 3.25 and 3.65 |
| Remaining risks | Timeleft could copy consent-first follow-up, or launch singles tables in Bengaluru (R16). Product pages describe features, not behaviour. Re-check before submission |
| Closure | **Corrective work complete; waiting on AP-1.** The reviewer's criterion that "the owner explicitly selects the thesis" can only be met by the owner. A5 and the revised AC-12 are specified (AC-T4, AC-T9) and run at build |
| Blocks architecture | Yes, until AP-1 is recorded |

### F03 · High · Schedule mismatch

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed arithmetic. Tier 1 needed 69 h against 42 h (6 h a day, 30 Nov–6 Dec). The "core-loop" fallback needed about 50 h, more than the 48 h available even using the deadline day. The six PoC timeboxes sum to 5 h 15 min, not 5 h. 146 MUSTs had been inherited without separating the submission from the launch |
| Corrective actions | Scope classes A–D and applicability for all 234 requirements plus the 17 proposed rows (REQUIREMENTS §0.6 and Appendix G, from `tools/scope_classes.py`). Of the 156 v0.2 MUST rows, 27 are now outside the submission (N/A or launch), each with a reason. D2-lite's must-list M1–M12 is sized at 26–40 h (midpoint 33 h), which is 78.6% of 42 h and leaves 9 h (21%) of contingency (`scope_budget.py`). There is an explicit cut order (S1–S3, then C1–C2) that never cuts correctness, isolation, authorisation, safety, honest labels or deployment. One format; date-only picks; no admin console, analytics, email, provider test mode, friends path, pack or "bring a friend" |
| Documents and sections | REQUIREMENTS §0.6, Appendix G, §17.2; THESIS §8, §9; EVALUATION §7.3, §7.4 (marked superseded), §12.5; REVISIONS RV-32, RV-33 |
| Verification | `scope_budget.py` and `scope_classes.py` executed; `trace_check.py` OK |
| Remaining risks | The hours are Claude's capability sizing, not the owner's estimate. At the high end only 2 h of contingency remain. At about 5 h a day, apply the cuts at the start; below that, reconsider D1. Gate A work on 30 Nov uses the same hours |
| Closure | **Corrective work complete; waiting on AP-2.** The owner confirms their hours and their own estimate |
| Blocks architecture | Yes, until AP-2 is recorded |

### F04 · High · Contradictory consent and visibility

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed in our own rows. FR-EVT-08 and EC-45 turned a "See again" plus a "Friends" pick into a friends connection that the "See again" picker never chose. AC-T4 and AC-22 allowed only mutual connections to see details, while FR-EVT-06 showed previews to all tablemates. The lifetime of raw picks and the moderators' access were unstated |
| Corrective actions | Date-only picks: at most two "See again", private, results at window close, one-sided picks deleted, the friends path deferred (OOS-21). A truth table with tested conditions. A role-and-stage visibility table (SEC-21): previews are limited to first name, age band, one line and intent, for confirmed tablemates from the reveal to window close; no one, moderators included, can read picks. Block and unmatch revoke access at once. AC-T4 rewritten. FR-EVT-06 and FR-EVT-08 rewritten. EC-45 withdrawn. §10.1 retention: picks deleted at window close |
| Documents and sections | THESIS §4.1, §4.4, §12.3; REVISIONS RV-34, RV-35, §4.2; REQUIREMENTS §10.1; EVALUATION PD-06, PD-26 |
| Verification | Specification review: every row of the truth table maps to AC-T4 conditions, and no other row grants visibility. Runtime tests run at build |
| Remaining risks | The absence of a match at window close is itself a weak signal, which is inherent to any mutual-match product. Its timing is fixed at window close to limit inference |
| Closure | **Corrective work complete; waiting on AP-1** (approval of the consent policy) |
| Blocks architecture | Yes, until AP-1 is recorded |

### F05 · High · Eligibility and queue unvalidated

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. FR-EVT-05 required an employer avoid-list that was placed in Tier 2. Typed tables did not implement all preferences. The toy model ignored eligibility and attendance. "Guaranteed" seat wording was impossible at low supply |
| Corrective actions | Hard constraints H1–H4: adults; slot, area and language; no blocked, repeat or reporter–subject pairs; at least two reciprocal candidates, by gender and age in both directions; single-gender tables only with every member's opt-in, because a table's make-up can reveal preferences. A wait-ordered queue with a stable tie-break, positions and plain reasons, and no paid or referral input. Rules for refills, smaller tables and cancellation with restore. No guarantee. The employer avoid-list is removed (OOS-20) and free cancellation or a block covers acquaintances. The inclusion limit is stated honestly |
| Documents and sections | THESIS §2, §4.6; REVISIONS RV-36 (FR-EVT-03, FR-EVT-05, AC-21, EC-43, EC-48); REQUIREMENTS HD-06; EVALUATION PD-04, PD-05, PD-15, PD-29, R18, R19 |
| Verification | **E1 executed.** All 12 fixtures passed, including determinism. Against exhaustive search over 400 random pools: 0 invalid tables, 0 double seats, 0 false-empty results, 0 reason disagreements. Over 26 weeks × 10 seeds: no silent drops; straight men about 4.8 weeks between seats, against 4.67 from the closed form |
| Remaining risks | Packing gap of one table in 4.5% of pools. The search limit hit 6% of unseated member-weeks at simulation scale. Same-gender seating is rare at pilot density (about 95 weeks between seats for women seeking women). About 1 table in 10 is cancelled after cancellations. All behaviour is assumed |
| Closure | **Corrective work complete; E1 passed; waiting on AP-1** (selection of the format and segment) |
| Blocks architecture | Yes, until AP-1 is recorded |

### F06 · High · Demo isolation gap

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. Fixed shared persona sets A, B and C would collide within a set. A global reset would interrupt other evaluators. The "one shared timeline" fallback broke isolation |
| Corrective actions | A new sandbox per login, seeded and with its own clock. A persona switcher, so one person can see both sides. An optional single-use, persona-specific pair link (FR-DEM-11). Reset and delete scoped to the sandbox. 7-day expiry. No global privileged action reachable from the web. FR-DEM-02 and FR-DEM-05–07, AC-17 and AC-24 rewritten. PoC-6's fallback withdrawn |
| Documents and sections | THESIS §4.3, §4.8, §12.3 (AC-T6); REVISIONS RV-38; REQUIREMENTS AC-17, Appendix E note; EVALUATION PD-20, PD-27 |
| Verification | **E2 executed.** Run 1: 9 of 10, because the 20-connection test hit the harness's listen backlog of 5; this is recorded. After fixing the harness, runs 2–5 each passed 10 of 10: same-login isolation, a 404 on cross-sandbox reads, the clock and reset scoped, the moderator scoped, pairing working and single-use, no global endpoint, forged sessions refused, and 20 concurrent same-credential logins isolated |
| Remaining risks | The probe is one in-memory process with a global lock, so it is not a test of a host, a database, sessions or CSRF and XSS |
| Closure | **Corrective work complete; E2 passed; waiting on AP-3** (ratifying the synthetic boundary) |
| Blocks architecture | Yes, until AP-3 is recorded |

### F07 · High · Incomplete transaction semantics

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. Holds, expiry, duplicate and late successes, exactly-once restores and the provider fallback were unspecified or ambiguous. The brief and form require no real payment (E0), so a labelled simulation is permitted |
| Corrective actions | The booking rules in THESIS §4.7: a 12-hour hold; confirmation by credit or by a labelled simulated payment of ₹299 that shows the meal exclusion and the terms; cutoff at the reveal; exactly-once restore or refund; a late or duplicate success refunded and never seated; full restore on platform cancellation; a safety exception for blocks after the reveal; no card or bank fields. SEC-22 holds the invariants. AC-T2 rewritten. Razorpay test mode removed from the MVP (E6 only if the owner brings it back) |
| Documents and sections | THESIS §4.5, §4.7, §12.3; REVISIONS RV-37 (FR-EVT-02, FR-EVT-04, SEC-22, AC-20, EC-46, EC-47); REQUIREMENTS CON-09; EVALUATION PD-14, PD-18, PD-28 |
| Verification | **E3 executed.** The last-seat race (50 threads, 6 seats) came out exactly full in 20 of 20 trials. 3,000 random sequences (120,000 operations) produced 0 violations of seven invariants. Both negative controls failed as expected: the unsafe check-then-insert variant oversold in 20 of 20; the late-confirm mutant broke invariants in 12 of 300 |
| Remaining risks | Single-node SQLite. No provider signatures. Only 14 late cancellations were exercised. The hold and cutoff lengths are assumptions |
| Closure | **Corrective work complete; E3 passed; waiting on AP-3** (the sandbox and simulated-payment policy) |
| Blocks architecture | Yes, until AP-3 is recorded |

### F08 · High · Public demo trust and dependency boundary

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. A simulated cohort badge on real sign-ups could make real strangers look verified. A verified email proves neither cohort nor age. Supabase's default SMTP reaches team addresses only. "Pending" sign-ups contradicted the acceptance test for a fresh sign-up. On 30 Nov: Supabase pauses free projects after a week of low activity and keeps the data [W82]; the Vercel pages fetched did not show the non-commercial clause recorded on 29 Nov [W83] |
| Corrective actions | The public demo is **synthetic-only**: published demo logins; a sandbox per login; no real sign-up, recovery, email, payment, venue or eLitmus data; the badge and checkout labelled as simulated; a privacy notice covering technical logs; 7-day expiry. Real sign-up becomes a launch requirement (FR-ACC-01 not applicable to the demo, OOS-23) with its own probe (E5). A launch cohort token proves eligibility only. No stack is chosen, and the hosting decision waits for E4 |
| Documents and sections | THESIS §4.8, §13; REQUIREMENTS §10.1, ER-11, CON-09, CON-12; REVISIONS RV-38, RV-43; EVALUATION PD-10, PD-22, PD-27, §12.4; RESEARCH finding 11 |
| Verification | E2 executed (above). E4: **not executed**. Only the terms were reviewed. It needs a host candidate and the owner's free accounts; neither is available here, and the workspace network blocks most hosts |
| Remaining risks | A free tier could pause, sleep or change its terms during the evaluation window (R4) |
| Closure | **Open.** E4 must run (owner action, about 1 hour, steps in `experiments/gateA/README.md`), and AP-3 must be recorded |
| Blocks architecture | Yes. AP-3 blocks Gate A. E4 blocks approval of the architecture (the host choice) |

### F09 · Medium · Unsupported outcome claims

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. "Pairing a million members takes seconds" described sampled one-to-one greedy pairing, not constrained table allocation. "Every man seated within three weeks" assumed every woman attends every week. Joel et al. and Lee and Niederle were stated more broadly than they support |
| Corrective actions | Qualifications in RESEARCH §6 and §9 and EVALUATION §6.6. Capacity stated as min(1, f·a/(1−f)): 4.7 weeks at 30% women and 50% participation. No-show stress: 37.7% of tables complete; 88.2% of 3:3 tables keep two candidates each, falling to 82.5% with correlated no-shows. The E1 simulation is reported with 10 seeds. No synthetic demand claims. The v0.1 experiment outputs are kept unchanged |
| Documents and sections | RESEARCH §6, §9; EVALUATION §6.6, §12.4, §12.6; THESIS §1, §4.6, §5, §11 |
| Verification | `stress_economics.py` and E1 executed; the reviewer's figures reproduced |
| Remaining risks | Every behavioural parameter is still an assumption (ASM-22) |
| Closure | **Closed; the reviewer to verify** |
| Blocks architecture | No |

### F10 · Medium · Unsupported economics

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. Contribution is negative at 0 or 1 paid seats. Break-even is 2, 4 or 5 paid seats at a host cost of ₹300, ₹900 or ₹1,200. A first-free pilot costs ₹3,000–12,000 a week. Capping by women's seats cuts the Base case from 1,125 to 608 tables a month at 30% women: ₹1.05 crore gross and ₹65 lakh contribution before fixed costs (₹21 lakh at ₹900 a table), against v0.1's ₹1.9 crore and ₹1.2 crore |
| Corrective actions | THESIS §10 rewritten. Gross, contribution and profit distinguished. A 12-month run-rate, not year-one revenue. Venue fees and sponsorship conditional. Willingness to pay is hypothesis H4. The four-seat pack is deferred |
| Documents and sections | THESIS §10, the appendix (Q8); EVALUATION §12.6; `stress_economics.py` |
| Verification | Executed. The original Base reproduces exactly when no cap binds |
| Remaining risks | Host cost, paid share and willingness to pay are unknown. This is a launch gate |
| Closure | **Closed for the foundation; the reviewer to verify.** Validation is a launch gate |
| Blocks architecture | No |

### F11 · Medium · Invalid pilot criteria

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. A 4-week pilot cannot measure week-6 retention or 30-day conversion for late entrants. A low report rate can reward underreporting. H7 did not measure hesitant members. The north star mixed dates with friendships |
| Corrective actions | H1–H7 rewritten with cohorts and windows: 6 weeks of tables plus 30 days of follow-up; at least 30 tables and 100 attendees; counts reported. A date-only north star confirmed by both sides. H7 measured on members who self-identify as hesitant. Safety measured by access and response, with report counts explicitly not a target. PD-24 (no interviews) preserved |
| Documents and sections | THESIS §12.1, §12.2; RESEARCH §10; REVISIONS RV-40; EVALUATION PD-30 |
| Verification | Specification review: each hypothesis has a denominator, a cohort and a window |
| Remaining risks | Runs only in an authorised pilot |
| Closure | **Closed for the foundation; the reviewer to verify** |
| Blocks architecture | No |

### F12 · Medium · Launch legal and safety risk

| Field | Detail |
|---|---|
| Disposition | **Deferred as a justified non-blocking item (launch gate).** Accepted in substance; the demo-side corrections are made now |
| Rationale and evidence | MeitY's FAQ, checked 30 Nov [W81], sets 7 days for general grievances, 36 hours for specified Rule 3(1)(b) grievances, 3 hours after a court or government order, and 2 hours for Rule 3(2)(b) complaints (exposure of private areas, nudity, sexual acts or impersonation, including morphed images). v0.2's FR-SAF-03 implied one universal 2-hour rule and "no round-the-clock staff". A hold triggered by a second report could be retaliatory. A photo-free product still faces text impersonation and coercion. **One point is kept, on evidence:** an automatic interim restriction for high-severity categories, pending human review with appeal. This is how a solo operator meets the real 2-hour window without 24/7 staff. The reviewer itself recommends "short risk-based restriction", so this refines its advice rather than contradicting it |
| Corrective actions | FR-SAF-03's legal statement corrected (applied in v0.3). Restriction depends on severity, not count. Appeal and misuse review added. No 24/7 claim; 112 shown. A launch checklist (LR-20): venue agreement, host training, incident plan, safe exit, refunds, age and alcohol rules, a legal and operator review, and a reachable grievance officer for 3-hour orders |
| Documents and sections | REQUIREMENTS FR-SAF-03; THESIS §4.9, §11, §12.3 (AC-T5); REVISIONS RV-39; EVALUATION PD-16; RESEARCH §7 |
| Verification | Primary-source check of the MeitY FAQ |
| Remaining risks | No legal review has been obtained, and none is claimed. The Dating Bill is pending and is not a safe harbour |
| Closure | **Deferred.** Reconsider before any real member, real event or real data, at launch-phase 1 ("Authorisation", THESIS §11) |
| Blocks architecture | No (the demo has no real users) |

### F13 · Medium · Unresolved authorisation and distribution

| Field | Detail |
|---|---|
| Disposition | **Deferred as a justified non-blocking item (launch gate).** Accepted in substance; the documents are corrected now |
| Rationale and evidence | Confirmed. The candidate base is not a mailing list for dating. A work email is not cohort proof. Employer-sponsored tables could reveal who takes part. Referral queue credit could pressure people |
| Corrective actions | A consent-first eLitmus channel, kept hypothetical: eLitmus sends one opt-in invitation, the product receives no candidate data, and no recruiter or employer has access. Employer-sponsored tables and referral credit are removed. The fallback is an open opt-in community. The rescoring shows D2-lite still ranks first when refusal is likely (73% of draws at an 80% chance of refusal) |
| Documents and sections | THESIS §2, §11, the appendix (Q7); RESEARCH O-8; REVISIONS RV-42; EVALUATION R17, §12.2 |
| Verification | Rescoring executed |
| Remaining risks | If eLitmus refuses, the commercial case weakens even though the ranking holds |
| Closure | **Deferred.** Reconsider when eLitmus answers Q-03, and before any outreach |
| Blocks architecture | No |

### F14 · Medium · Acceptance quality

| Field | Detail |
|---|---|
| Disposition | **Partially accepted** |
| Rationale and evidence | Accepted: 2 testers against 3 harmonised to 3; landing paint separated from interaction; AC-21's trivial pass on zero tables removed; monitoring separated from an uptime guarantee; complete state changes tested rather than scripted screens. **Not accepted: dropping the perception check.** The brief's test is "not another Tinder or Hinge clone" (S-19, S-24), and evaluators judge it by what they perceive. A short perception check is therefore relevant. It is kept as a **secondary** test beside the primary behaviour comparison |
| Corrective actions | AC-T1–AC-T10 rewritten and mapped to the review's set A1–A8 and to AC-19–AC-28. AC-T9: a five-scenario behaviour script as primary, with "at least two of three name the consent rule unprompted" as secondary. AC-T10: warm load within 3 s, cold start measured, a 15-second threshold that forces a host change or disclosure, three days of checks |
| Documents and sections | THESIS §12.3; REVISIONS RV-41; REQUIREMENTS NFR-USE-01 (proposed), AC-17 |
| Verification | Specification review: each AC has a fixture, a pass rule and recorded conditions |
| Remaining risks | The perception check uses a small sample and is indicative only |
| Closure | **Closed; the reviewer to verify** |
| Blocks architecture | No |

### F15 · Low · Document drift

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. AP-1 and AP-2 had defaults "if you say nothing". RV-27 adopted defaults. PD-22 named a default stack. The data inventory still listed photos and GPS. REVISIONS §3 said "every MUST stands" |
| Corrective actions | All defaults withdrawn, and approvals are recorded explicitly with date and reason (THESIS §16; EVALUATION §10; REVISIONS §4.4). RV-27 withdrawn. PD-22: no stack. §10.1 applicability column added. REVISIONS §3 corrected. Versions and change IDs synchronised. CHANGELOG.md added |
| Documents and sections | All five documents; CHANGELOG.md |
| Verification | `consistency_check.py` (IDs defined, numbers match the outputs, withdrawn content absent): no problems |
| Closure | **Closed; the reviewer to verify** |
| Blocks architecture | No (the approvals themselves are tracked under F03 and AP-1–AP-3) |

### F16 · Low · Naming and copy

| Field | Detail |
|---|---|
| Disposition | **Accepted** |
| Rationale and evidence | Confirmed. "Guaranteed" seats and balance, and an unqualified "verified" |
| Corrective actions | "Guarantee" appears only in negations. "Verified (simulated)" in the demo. A working-name note. No eLitmus marks or affiliation claim. The footer disclaimer is kept |
| Documents and sections | THESIS (header, §2, §3, §4.8, §6); RESEARCH; REVISIONS RV-44 |
| Verification | `consistency_check.py` "guarantee" scan: no problems |
| Remaining risks | No trademark search, which is deferred to pre-launch (LR-14) |
| Closure | **Closed for the submission; the reviewer to verify** |
| Blocks architecture | No |

## 4. The reviewer's alternative direction, evaluated

The review proposed "scheduled mutual-consent introductions at a single curated public meetup without elaborate tables" (D7 here). It was scored with the same weights and the same shared uncertainties as everything else (EVALUATION §12.3):

- D7 scores 3.25, against 3.75 for D2-lite, and ranks first in 1.9% of correlated draws.
- **For D7:** the least software, and more people met per evening.
- **Against D7:**
  - Mixers with mutual match cards are long established, so the format adds no differentiation.
  - Open mingling is the hardest setting for the hesitant members the owner worried about.
  - It needs 20–40 people at one time and place, which worsens the cold start.
  - Evaluators would see less of a working product (S-31).

**Not adopted.** Revisit only if a pilot shows that small tables cannot be filled. The review itself recommended retaining D2-lite, and its suggested D2-lite planning score (3.65) is close to the independent rescoring (3.75). The difference is one judgement: I scored safety 3, not 4, for launch realism, and moved eLitmus's permission into a shared factor.

## 5. Recommendations adopted differently, with reasons

| Review recommendation | What was done instead | Why |
|---|---|---|
| "Date-only if constrained" or separate date and friend toggles (D-A4) | Date-only | Halves the consent surface and the tests, and removes the north star's ambiguity. Friendship is deferred, not designed away |
| One format | A café table of six, about 90 minutes. Not v0.1's coffee-for-four | A six-seat table keeps two candidates for everyone after one no-show (88% of 3:3 tables, against 52% for 2:2). A short daytime café format keeps the low-pressure benefit |
| Drop the subjective difference-recall test | Kept as secondary, with a behaviour comparison as primary | §3, F14 |
| Avoid automatic holds | Automatic *interim* restriction kept, but only for high-severity categories, with review and appeal | §3, F12; the 2-hour window [W81] |
| A score vector of 4,3,4,3,3,4,4,4 for D2-lite | 4,3,4,5,3,3,4,4, with permission as a shared factor | Separates the shared risk (permission) from the direction's own merits. Safety is scored at launch realism. Both give D2-lite first place |
| E4 before architecture | E4 before architecture **approval** | E4 needs a host candidate, which is itself an architecture choice. The review's own plan says "before final architecture approval" |

## 6. Verification performed (all executed unless marked)

| Activity | Output | Result |
|---|---|---|
| E0 source capture and register check | `sources/`, `experiments/gateA/e0_results.json` | Pass |
| WebFetch of official pages (Timeleft ×5, MeitY, Supabase, Vercel ×2) | PRODUCT_RESEARCH.md W76–W83 | Verified, with one conflict between Timeleft pages recorded |
| E1 seating probe | `e1_results.json`, `e1_stdout.txt` | Pass, limits recorded |
| E2 isolation probe | `e2_results.json`, run-1 failure kept | Pass after a harness fix |
| E3 booking probe | `e3_results.json` | Pass; both negative controls failed as they should |
| Capacity, no-show and economics stress | `stress_economics.json` | Reviewer's figures reproduced; v0.1 corrected |
| Correlated rescoring | `rescore_correlated.json` | D2-lite first in 77% |
| Scope arithmetic | `scope_budget.json`, `scope_classes.json` | 33 h midpoint against 42 h; 27 MUST rows out of the submission |
| Traceability, lint and cross-document checks | `tools/trace_check.py`, `lint_md.py`, `consistency_check.py` | OK, no problems |
| **Not executed** | E4 (hosting), E5 (sign-up), E6 (provider sandbox), E7 (pilot) | E4 is an owner action. E5 and E6 are out of scope. E7 is launch |

## 7. Decisions requiring the owner

The review's D-A1–D-A8 are consolidated into three approvals. None is approved by silence. Record each as accept, modify or reject, with the date and a reason.

| Approval | Covers (review IDs) | Recommendation |
|---|---|---|
| **AP-1** Adopt D2-lite | D-A1 (direction), D-A4 (consent), D-A5 (segment and inclusion limits), D-A7 (consent-first channel as a hypothesis) | Accept |
| **AP-2** Hours and target | D-A2: your hours a day, your own estimate of M1–M12 (sized at 26–40 h), target 6 Dec with 7 Dec as buffer | Accept at about 6 h a day; otherwise apply the cut order |
| **AP-3** The demo boundary | D-A3 (synthetic-only), D-A6 (simulated checkout), D-A8 (evaluator access through published demo logins, a sandbox per login) | Accept |

**Owner action, not a decision:** run E4 on your free accounts, in about 1 hour, before the architecture is approved.

**Preserved owner decisions:**

- Saksham is the owner.
- The deadline is 7 Dec 2026.
- There are no interviews before submission.

## 8. Post-remediation self-review against the brief

| Check | Result |
|---|---|
| Every mandatory requirement accounted for | Yes. VALIDATION_MATRIX.md maps all 251 rows. 166 mandatory rows; 139 are in the submission with acceptance criteria, and 27 are not applicable or launch items, each with a reason |
| No explicit constraint violated | None violated. ER-11 is now satisfied within the form's constraint. The zero-spend wording now matches S-44 |
| Material research claims supported | Yes, after qualification. Timeleft was re-verified, simulation claims are conditional, and vendor surveys are labelled C |
| The direction is defensible | Yes. It passes the gates, is the most robust option under correlated uncertainty, and makes narrow, testable claims |
| Scope, requirements, research and evaluation consistent | Yes. `consistency_check.py` reports no problems, and superseded v0.1 statements are marked in place |
| The MVP is useful, coherent, feasible and scoped | A complete loop in 26–40 h, with a cut order that protects the invariants. Feasibility rests on E1–E3 passing and is pending E4 and AP-2 |
| Acceptance criteria measurable | Yes. AC-T1–AC-T10 each have fixtures or a protocol and a pass rule |
| Architecture-blocking uncertainties addressed | All except E4 (owner action) and the three approvals |
| No new inconsistencies introduced | The checks pass. One collision was found and fixed: the reviewer's source IDs R10 and R11 against our risk IDs |
| Remaining risks and assumptions documented | Yes: THESIS §14; EVALUATION §8 and §12.7 (R16–R19 added); ASM-22 |
| Human decisions preserved or escalated | Preserved: the owner, the deadline, no interviews. Escalated: AP-1–AP-3, with no defaults |
| Scope expanded unnecessarily? | No. Scope shrank (one format, date-only, synthetic-only). The new artefacts are verification only |

**Limits of this self-review.** It was done by the author of the remediation. Whether Gate A passes is the independent reviewer's call.
