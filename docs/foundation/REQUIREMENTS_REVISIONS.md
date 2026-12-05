# Proposed revisions to REQUIREMENTS.md

> What should change in the requirements baseline now that a product direction has been recommended. Nothing here has been applied except RV-01 and RV-02, which are facts the owner supplied. Everything else waits for approval and, once approved, goes into REQUIREMENTS.md v0.3 with a change-log entry.

| Field | Value |
|---|---|
| Document | REQUIREMENTS_REVISIONS.md |
| Version | 0.2 (Gate A remediation). v0.1 is preserved at git tag `gateA-reviewed` |
| Date | 29 Nov 2026 (v0.1); 30 Nov 2026 (v0.2) |
| Owner | Saksham |
| Applies to | REQUIREMENTS.md v0.3 |
| Basis | PRODUCT_THESIS.md v0.2 (pending AP-1–AP-3), SOLUTION_EVALUATION.md v0.2 (PD-01–PD-30, §12), PRODUCT_RESEARCH.md v0.2, the Gate A review and REMEDIATION_REPORT.md, and probes E0–E3 (`experiments/gateA/`) |

## How to read this

- **Applied** means the change is already in REQUIREMENTS.md v0.2. Only facts supplied by the owner are applied.
- **Proposed** means it is not applied.
- **v0.2 (Gate A): nothing is approved by silence.** Each approval (AP-1, AP-2, AP-3) is recorded explicitly as accept, modify or reject, with a date and a reason. The approval each row needs is in §4.4. RV-27's "adopt the defaults" is withdrawn. RV-29 is superseded. RV-30 is the owner's own decision and stands.
- §4 holds the Gate A revisions (RV-31–RV-46). Where a v0.1 row is amended, its status below says by which RV.
- No existing requirement is deleted. Requirements that stop applying are marked **not applicable** with a reason, so the trace stays intact.
- New IDs continue the existing series. New functional requirements for events and tables use a new group, FR-EVT.

---

## 1. Summary

| ID | Type | What changes | Affected IDs | Why | Status | Approver |
|---|---|---|---|---|---|---|
| RV-01 | Fact | Owner is Saksham | Document control | Supplied by the owner | **Applied in v0.2** | — |
| RV-02 | Fact | Submission deadline is 7 Dec 2026 | AMB-01, ASM-01, Q-01 resolved; CON-03, HD-18, §0.2 and §0.3 updated | Supplied by the owner | **Applied in v0.2** | — |
| RV-03 | Decision and new requirements | HD-01 is answered by PRODUCT_THESIS.md. FR-DIFF-01 is satisfied by it. Add FR-EVT-01–FR-EVT-10. FR-MAT-09 is read as "why you were seated at this table" | HD-01, FR-DIFF-01–03, FR-MAT-01, FR-MAT-09, Appendix A | PD-01, PD-04, PD-05, PD-06, PD-09 | Proposed; FR-EVT rows amended by RV-33–RV-37 (§4.2) | Owner (AP-1) |
| RV-04 | Decision | Segment: verified 2020–23 cohort members in Bengaluru, two clusters; launch mechanism: waitlist plus the density rule (an evening opens only when three balanced tables fill) | IR-23, IR-24, FR-GRO-03, ASM-03 | PD-02 | Proposed; the segment is conditional on eLitmus (RV-42) | Owner |
| RV-05 | Decision | Relationship intent: serious dating by default, plus an explicit friends path | HD-02, AMB-16 | PD-03; PRODUCT_RESEARCH.md finding 4 | Proposed; amended by RV-34 (friends path deferred) | Owner |
| RV-06 | Decision | Verification: simulated eLitmus account link plus a verified email in the demo; a consented eLitmus link with no scores at launch; work-email fallback | HD-04, FR-SAF-05, HD-17 | PD-10 | Proposed; amended by RV-38 (no verified email in the demo) | Owner; eLitmus for launch |
| RV-07 | Decision | No caste, religion or income fields; diet is optional and used only to choose venues; orientation is required for seating and kept private | HD-05, FR-PRO-05, NFR-ETH-02 | PD-11 | Proposed; amended by RV-43 (no diet field) | Owner |
| RV-08 | Decision and reprioritisation | Pay per seat after a free first table, plus a four-seat pack without auto-renewal; Razorpay test mode with a simulated fallback. FR-MON-06 becomes MUST\* (only if subscriptions or trials exist, which they do not). AC-10 is retargeted to booking a seat without credit | HD-07, HD-08, FR-MON-02, FR-MON-03, FR-MON-06, AC-10 | PD-13, PD-18 | Proposed; amended by RV-33 (no pack) and RV-37 (simulated checkout only) | Owner |
| RV-09 | New requirement | No-show rule (FR-EVT-04) | FR-MON-04 | PD-14 | Proposed; amended by RV-37 | Owner |
| RV-10 | Decision | No AI features in the product. FR-AI-01–FR-AI-07 do not apply. Add OOS-18 | HD-14, FR-AI-01–07 | PD-17 | Proposed | Owner |
| RV-11 | Decision | Standalone working brand "Tablemates"; footer says it is a concept built for the eLitmus assignment, not an eLitmus service; legal pages name "Demo operated by Saksham for an eLitmus assignment" | HD-03, HD-20, LR-14 | PD-19 | Proposed | Owner; eLitmus before any eLitmus naming (Q-03) |
| RV-12 | Decision and not applicable | No photos or media anywhere. FR-PRO-02 and SEC-05 do not apply; FR-MSG-05 takes its "disallowed" option; SEC-14 shrinks to "answers are visible only to tablemates"; HD-10 becomes initials avatars; HD-15 becomes pre-moderation of free-text answers for non-demo accounts; AC-09 is retargeted to a reported message | HD-10, HD-15, FR-PRO-02, FR-MSG-05, SEC-05, SEC-14, AC-09 | PD-07 | Proposed | Owner |
| RV-13 | Decision | No private contact until two people have attended the same table and picked each other | HD-16, FR-MAT-03 | PD-08 | Proposed | Owner |
| RV-14 | Not applicable and new requirement | Area clusters only, so FR-MAT-08 and SEC-04 do not apply. Add SEC-20 on disclosing venues | FR-MAT-08, SEC-04 | PD-12 | Proposed | Owner |
| RV-15 | Reprioritisation | IR-28 (gender imbalance) rises from SHOULD to MUST, because the thesis depends on it; fair visibility (FR-MAT-07) is delivered by seating rotation (FR-EVT-03) | IR-28, FR-MAT-07 | PD-15; SOLUTION_EVALUATION.md §6 | Proposed; the queue rule is amended by RV-36 | Owner |
| RV-16 | Reprioritisation | IR-04 (time-based mechanics shown in one sitting) changes from MUST\* to MUST, because the table lifecycle is time-based | IR-04, FR-DEM-06 | PD-20 | Proposed | Owner |
| RV-17 | New requirement and reprioritisation | Add FR-SAF-11 (in-person conduct reports). FR-SAF-10 (date-safety tools) rises from COULD to SHOULD, because it fits the thesis | FR-SAF-10 | PD-16 | Proposed; FR-SAF-11 amended by RV-39; FR-SAF-10 stays SHOULD but is deferred | Owner |
| RV-18 | New requirement | Add LR-20 (in-person events) | LR-10 | PD-16; PRODUCT_RESEARCH.md §7 | Proposed | Owner |
| RV-19 | Change | Appendix E personas rewritten for the table lifecycle | Appendix E, FR-DEM-01, FR-DEM-02 | PD-20 | Proposed; amended by RV-38 (a sandbox per login) | Owner |
| RV-20 | Change | FR-DEM-04 adds: seeded venues are fictional, and no real business is implied | FR-DEM-04, IR-27 | PD-20 | Proposed | Owner |
| RV-21 | New acceptance scenarios | Add AC-19–AC-28 (PRODUCT_THESIS.md AC-T1–AC-T10) | §17.1 | Thesis acceptance | Proposed; AC-19–AC-28 replaced by RV-41 | Owner |
| RV-22 | Change | AC-12 clone test also covers Timeleft, Dine O'Clock and Breeze | AC-12, AMB-04 | R1 in SOLUTION_EVALUATION.md §8 | Proposed; amended by RV-41 | Owner |
| RV-23 | Change (HD-21) | NFR-USE-01 fit criterion defined for the table loop | NFR-USE-01, HD-21 | AC-19 | Proposed; amended by RV-41 | Owner |
| RV-24 | New assumptions | Add ASM-18–ASM-21 | §13 | PRODUCT_THESIS.md §14 | Proposed | Owner |
| RV-25 | New out-of-scope items | Add OOS-15–OOS-18 | §18 | PRODUCT_THESIS.md §9 | Proposed | Owner |
| RV-26 | New edge cases | Add EC-42–EC-48 | §15 | The table lifecycle | Proposed; EC-43, EC-45, EC-47 and EC-48 amended by RV-34, RV-36 and RV-37 | Owner |
| RV-27 | Decisions | Adopt the §19 recommended defaults for HD-06 (all genders and orientations, through table types), HD-09 (retention as in §8.3), HD-11 (one-click sign-in plus README), HD-12 (public repository), HD-13 (live until 22 Dec 2026) and HD-19 (README note on AI help) | HD-06, HD-09, HD-11, HD-12, HD-13, HD-19 | No reason found to differ from the defaults | **Withdrawn at Gate A** (no defaults on silence). The HD items stay open in REQUIREMENTS.md §19 with v0.3 recommendations | Owner |
| RV-28 | Decision | Target submission 6 Dec 2026, keeping 7 Dec as buffer | HD-18 | SOLUTION_EVALUATION.md §7.4 | Proposed | Owner |
| RV-29 | Decision and new requirement | Two formats (dinner for six, coffee for four), each with a fixed end time, and conversation cards, added to FR-EVT-01 and FR-EVT-06; add FR-EVT-11 "bring a friend" | FR-EVT-01, FR-EVT-06, FR-GRO-02 | PD-23; hesitancy (R15) | **Superseded by RV-33** (one format; "bring a friend" deferred) | Owner |
| RV-30 | Decision | No user interviews before submission. The hypotheses H1–H7 are measured by the product instead; the funnel in FR-GRO-04 must include the first-booking rate within 14 days | FR-GRO-04, IR-13 | PD-24 | **Owner decision, 29 Nov 2026 (preserved)** | Owner |

---

## 2. Proposed new and changed rows

These are written in REQUIREMENTS.md's own table formats so they can be pasted into v0.3.

### 2.1 New section §6.15 Events and tables (RV-03, RV-09, RV-15)

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-EVT-01 | Admins can create venues and events, each with a date, start and end time, format (dinner for six or coffee for four), area cluster, table type, seats per table and price. A venue's address is visible to booked members only, from 24 hours before the table. | A member without a booking cannot obtain a venue address through the interface or the API (test). | MUST | S-14, S-17; FR-DIFF-01 |
| FR-EVT-02 | Members can book one seat per event with a free first-table credit or a paid seat, and can cancel free of charge until 24 hours before. | Booking, use of credit and cancellation work from a demo persona; the price and cancellation terms are shown before payment (AC-20). | MUST | S-16, F-08; FR-MON-04 |
| FR-EVT-03 | When one side's seats for a table type are full, members on that side join a waitlist ordered by waiting time, then referral credit. They see an honest estimate and cannot pay to move up. | The waitlist order follows waiting time and then referral credit, and no paid priority exists (test). | MUST | S-11, S-17; IR-28, FR-MAT-07 |
| FR-EVT-04 | A no-show forfeits the seat or credit, and two no-shows within 60 days pause booking for 30 days. Members see the rule before booking. | The rule is shown before booking and applied automatically (test). | SHOULD | S-16; FR-MON-04 |
| FR-EVT-05 | Seating forms tables of four to six, balanced for the table type. It respects each member's stated age range, area, language, blocks, previous tablemates and employer avoid-list, and uses questionnaire similarity only to break ties. | AC-21 passes. | MUST | S-19, S-24; FR-MAT-01, FR-MAT-02 |
| FR-EVT-06 | Each table moves through booked, revealed (24 hours before), checked in, picks open and picks revealed. At reveal, members see their tablemates' first names, ages and two answers each, and no photos; at the table they can open conversation cards drawn from everyone's answers. | State changes are tested, and a demo persona can fast-forward only its own set's table (AC-24). | MUST | S-24, S-35; IR-04, FR-DEM-06 |
| FR-EVT-07 | Attendance is confirmed with a per-table code that the host shows at the venue. Only attendees who checked in can pick, or be picked by, each other. | A member who did not check in cannot pick or be picked for that table (test). | MUST | S-17; FR-MAT-03 |
| FR-EVT-08 | After a table, each attendee can mark each tablemate "See again" (at most two per table), "Friends" or "Pass". Picks are private. When the window closes, a mutual "See again" creates a match, any other mutual interest creates a friends connection, and a pass reveals nothing. | No pick is visible to anyone before the window closes, and only mutual outcomes are ever shown (AC-22). | MUST | S-19, S-24; FR-MAT-03, FR-MAT-04 |
| FR-EVT-09 | A match offers a second-meet planner: a one-to-one meeting at suggested public venues, or two seats together at an upcoming table. | Both options work from a demo persona. | SHOULD | S-24; FR-DIFF-02 |
| FR-EVT-10 | A host role sees tonight's tables and check-in status and can file reports, with no access to members' answers or messages. | Role permissions are tested (SEC-09). | SHOULD | S-17; FR-ACC-07 |
| FR-EVT-11 | A member can book two seats together for themselves and a friend who is also a verified member; seating keeps the two at the same table and counts both towards the table's balance. | Over generated pools, booked pairs are always seated together and tables stay balanced (extends AC-21). | SHOULD | S-17, S-24; FR-GRO-02 |

### 2.2 Safety, legal and security (RV-14, RV-17, RV-18)

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-SAF-11 | Attendees can report a tablemate's in-person conduct from the picks screen. From that moment the two are never seated together again, and a second independent report puts the reported account on hold pending review. | AC-23 passes. | MUST | S-17; IR-10 |

| ID | Requirement | Basis | Demo (submission) | Launch | Pri | Trace |
|---|---|---|---|---|---|---|
| LR-20 | In-person events. | Consumer-protection rules on cancellation and refunds (LR-10); state excise rules on alcohol (not yet researched); a general duty of care | The platform sells no food or alcohol. Cancellation and refund terms are shown before payment. Venues are fictional. A conduct code covers members and hosts. | A legal review of venue agreements, liability, incident handling and state drinking-age rules before the first real table. | MUST | S-17 |

| ID | Requirement | Pri | Trace |
|---|---|---|---|
| SEC-20 | Venue addresses and table times are disclosed only to booked attendees and only from the reveal time. A member's area cluster is never shown to anyone who is not a tablemate. | MUST | S-17; FR-EVT-01 |

### 2.3 Changes to existing rows

| ID | Current (v0.2) | Proposed |
|---|---|---|
| IR-04 | Pri MUST\* | Pri MUST (RV-16) |
| IR-28 | Pri SHOULD | Pri MUST (RV-15) |
| FR-SAF-10 | Pri COULD | Pri SHOULD (RV-17) |
| FR-MON-06 | Pri MUST | Pri MUST\*, applying only if subscriptions or trials exist (RV-08) |
| FR-PRO-02, SEC-05 | Conditional on photos | Marked not applicable while OOS-15 holds (RV-12) |
| FR-MSG-05 | Media restricted, either disallowed or blurred | Media disallowed (RV-12) |
| SEC-14 | Discourage leaks and screenshots | Answers are visible only to tablemates, and there are no photos to leak (RV-12) |
| FR-MAT-08, SEC-04 | Conditional on location | Marked not applicable: area clusters only (RV-14) |
| FR-AI-01–FR-AI-07 | Conditional on HD-14 | Marked not applicable: HD-14 is "none" (RV-10) |
| FR-MAT-09 | Members can see why a candidate is shown | Members can see why they were seated at a table (shared area, intent, age range; never a compatibility score) (RV-03) |
| FR-DEM-04 | Synthetic profiles are labelled | Adds: seeded venues are fictional, and no real business is implied (RV-20) |
| NFR-USE-01 | 3 minutes or less from a demo persona, 7 minutes or less from a fresh sign-up | 3 minutes or less from a demo persona to a mutual reveal and a sent message; 7 minutes or less from a fresh sign-up to a booked seat; timed with 3 people (RV-23) |
| AC-09 | A photo reported as intimate imagery is hidden within 1 minute | A message reported as sexual harassment or a threat is hidden from the reporter's view within 1 minute and placed at the top of the moderator queue (RV-12) |
| AC-10 | A free member at a premium limit sees the upgrade screen | A member with no free credit who books a seat sees the tax-inclusive price, what it includes and the cancellation terms with equal prominence for declining, before any payment (RV-08) |
| AC-12 | 3 people who know Tinder and Hinge name differences | 3 people who know Tinder or Hinge and 1 who knows Timeleft, Dine O'Clock or Breeze each name at least 3 differences after 3 minutes (RV-22) |

### 2.4 New acceptance scenarios (RV-21)

The full wording is in PRODUCT_THESIS.md §12.3; each row below maps one of them to a new ID.

| ID | Scenario | Verifies |
|---|---|---|
| AC-19 | PRODUCT_THESIS.md AC-T1: two newcomers on a phone and a laptop reach a mutual reveal and send a message within 3 minutes | NFR-USE-01, FR-DIFF-03 |
| AC-20 | AC-T2: tax-inclusive price and terms before payment; test checkout completes; exactly one seat on repeated callbacks; abandoned payment holds no seat after 15 minutes | FR-MON-03, FR-MON-04, FR-MON-07, FR-EVT-02 |
| AC-21 | AC-T3: over 1,000 generated pools, no blocked pair, previous tablemates, out-of-range age, unbalanced dating table or double-used seat | FR-EVT-05 |
| AC-22 | AC-T4: only mutual matches and friends connections can see each other's details or messages; no pick is visible before the window closes | FR-EVT-08, FR-MAT-03 |
| AC-23 | AC-T5: a report hides content within 1 minute, prevents co-seating at once, is queued by severity, and a second independent report holds the account | FR-SAF-02–04, FR-SAF-11 |
| AC-24 | AC-T6: persona sets A, B and C are independent when fast-forwarded, and reset meets AC-17 | IR-03, FR-DEM-05, FR-EVT-06 |
| AC-25 | AC-T7: the landing page shows the problem, audience, difference and 3-minute path without scrolling on a laptop | IR-05, FR-GRO-01 |
| AC-26 | AC-T8: AC-05, AC-06 and AC-11 pass | IR-09 |
| AC-27 | AC-T9: the extended clone test (AC-12 as revised) passes | ER-05, ER-07 |
| AC-28 | AC-T10: first meaningful screen within 3 s after 30 minutes idle; reachable until 22 Dec 2026 | NFR-AVL-01, NFR-AVL-03 |

### 2.5 New assumptions (RV-24)

| ID | Assumption | Basis | If wrong | Approval |
|---|---|---|---|---|
| ASM-18 | Partner venues will host weeknight tables at no cost to the platform. | Stranger-dinner events already run in Bengaluru venues (PRODUCT_RESEARCH.md §5.3) | Cost per table rises and the price must change | ⚠️ Pilot |
| ASM-19 | A host can be found for every table, from venue staff or trained volunteer members. | None yet | The safety design weakens | ⚠️ Pilot |
| ASM-20 | Women are about 30% of the cohort's sign-ups (a number for ASM-05). | AISHE engineering enrolment (PRODUCT_RESEARCH.md §4.1) | Men's waiting time between seats changes (SOLUTION_EVALUATION.md §6.5) | ⚠️ Q-04 |
| ASM-21 | In person, people are no more selective than on apps. | None; the toy model's base case | Fewer mutual picks per table | ⚠️ Pilot (H1) |

### 2.6 New out-of-scope items (RV-10, RV-25)

| ID | Out of scope | Reason | Revisit when | Trace |
|---|---|---|---|---|
| OOS-15 | Photo uploads of any kind | PD-07: people meet in person; removes moderation and leak risks | After a pilot, if members ask for it | S-17 |
| OOS-16 | A venue marketplace, venue payouts and host payments | Not needed for the demo | Launch | S-44 |
| OOS-17 | Selling food or alcohol | Legal exposure; venues handle their own orders | Not planned | S-17 |
| OOS-18 | AI features in the product | PD-17: evidence against prediction and free-tier terms | After the pilot, with a paid tier and FR-AI-01–07 | S-17, S-29 |

### 2.7 New edge cases (RV-26)

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-42 | Someone does not turn up and the table is unbalanced. | The table goes ahead; picks work among those who checked in; the no-show rule applies. | FR-EVT-04, FR-EVT-07 |
| EC-43 | Two people who know each other (colleagues, exes) are about to be seated together. | The employer avoid-list and blocks prevent it, and a member can ask to be reseated before the reveal. | FR-EVT-05 |
| EC-44 | The picks window closes and someone made no picks. | Treat them as passes, and send no reminder after the window closes. | FR-EVT-08 |
| EC-45 | One person picks "See again" and the other "Friends". | Create a friends connection; neither learns the other's exact pick. | FR-EVT-08 |
| EC-46 | A venue cancels on the day. | Tell members at once and restore seats and credits; nobody is penalised. | FR-EVT-02, LR-20 |
| EC-47 | A member blocks a tablemate after the reveal but before the table. | Offer the blocker a seat at another table at no cost; the blocked person is not told why. | FR-SAF-01, FR-EVT-05 |
| EC-48 | Bookings close with too few people on one side for a balanced table. | The table does not run; booked members are offered the nearest alternative or their seat back. | FR-MAT-06, FR-EVT-03 |

### 2.8 Appendix E personas, rewritten (RV-19)

Three identical sets (A, B and C) so that evaluators working at the same time do not collide. Names are examples.

| Persona | Purpose | State |
|---|---|---|
| Priya (member) | The core loop | Attended last night's table; picks open; a seeded mutual "See again" with Arjun |
| Arjun (member) | The other side of the loop | Same table; has already picked Priya |
| Meera (member) | The friends path | Same table; has picked Priya as "Friends" |
| Kavya (member) | Paying for a seat | No free credit left; can book with a test payment |
| Rohan (member) | The long-side waitlist | Waitlisted for the next evening, with an estimate |
| New member | Onboarding from scratch | Verified email, empty profile |
| Host (demo) | The host view | Tonight's tables and check-in status |
| Moderator (demo) | Moderation | Restricted role; seeded reports, including a high-severity in-person one |

### 2.9 Proposed answers to §19 decisions

| ID | Proposed answer | RV |
|---|---|---|
| HD-01 | PRODUCT_THESIS.md | RV-03 |
| HD-02 | Serious dating by default, plus a friends path | RV-05 |
| HD-03 | Standalone working brand; eLitmus naming only with eLitmus's agreement | RV-11 |
| HD-04 | Simulated eLitmus link plus verified email (demo); consented eLitmus link (launch); work-email fallback | RV-06 |
| HD-05 | Collect no caste, religion or income; diet optional for venues only | RV-07 |
| HD-06 | All genders and orientations, through table types | RV-27 |
| HD-07 | Pay per seat after a free first table | RV-08 |
| HD-08 | Razorpay test mode, with a simulated fallback | RV-08 |
| HD-09 | Retention as proposed in §8.3 | RV-27 |
| HD-10 | No photos; initials avatars | RV-12 |
| HD-11 | One-click sign-in plus README, mentioned in a form answer | RV-27 |
| HD-12 | Public repository | RV-27 |
| HD-13 | Live until 22 Dec 2026 | RV-27 |
| HD-14 | No AI in the product | RV-10 |
| HD-15 | Not applicable to photos; pre-moderate free-text answers from non-demo accounts | RV-12 |
| HD-16 | Never; contact only after the same table and a mutual pick | RV-13 |
| HD-17 | Never use assessment data | RV-06 |
| HD-18 | Target 6 Dec 2026; deadline 7 Dec (applied) | RV-02, RV-28 |
| HD-19 | README note listing where AI helped | RV-27 |
| HD-20 | "Demo operated by Saksham for an eLitmus assignment" | RV-11 |
| HD-21 | Targets as revised in RV-23 and AC-19–AC-28 | RV-21, RV-23 |

---

## 3. What does not change

- Every explicit requirement (ER-01–ER-20) stands. ER-02, ER-03 and ER-11 were reworded from the sources in REQUIREMENTS.md v0.3 (probe E0). (v0.1 also said "every MUST stands", which contradicted the rows this document marks not applicable. Gate A, F15: not every MUST applies to the D2-lite submission. REQUIREMENTS.md Appendix G classifies all 234 requirements, and 27 MUST rows are not applicable or are launch obligations, each with a reason.)
- The legal analysis (§8), the security requirements (§9) and the data requirements (§10) stand, with the additions above.
- The technology stack stays open (§11.2). No default candidate either (PD-22 as revised at Gate A).

---

## 4. Gate A revisions (v0.2, 30 Nov 2026)

The independent Gate A review failed the v0.1 baseline. REMEDIATION_REPORT.md gives the disposition of each finding and its evidence. The rows below are the requirement-level consequences. They keep existing IDs and continue the series for new ones. Except where marked "Applied in REQUIREMENTS.md v0.3" (corrections that come from the sources or the law), each is **proposed** and needs the approval named in §4.4.

### 4.1 Summary

| ID | Type | What changes | Affected IDs | Why (finding, evidence) | Status | Approver |
|---|---|---|---|---|---|---|
| RV-31 | Source correction | §2 provenance with stored captures; ER-02 and ER-03 reworded (explain in writing; the in-product parts are IR-06 and IR-08); ER-11's access route (published synthetic demo logins, a sandbox per login); CON-02 "not expected to spend"; CON-12, AMB-02, Q-02 | ER-02, ER-03, ER-11, CON-02, CON-12, AMB-02, Q-02 | F01; E0 | **Applied in v0.3** | — (source-driven) |
| RV-32 | Scope classes and reprioritisation | Classes A–D and applicability for every requirement (Appendix G; §4.3 below). IR-08 MUST to SHOULD (derived; measurement is a launch item) | All; IR-08 | F03; E0 (S-15 says "thinking about") | **Applied in v0.3** | — (source-driven) |
| RV-33 | Decision | One format: a hosted café table of six, about 90 minutes, fixed end time, conversation cards. Coffee-for-four, dinner, "bring a friend" (FR-EVT-11 to OOS-19) and the four-seat pack are deferred | FR-EVT-01, FR-EVT-06, FR-EVT-11, FR-MON-03 | F03, F09 | Proposed | Owner (AP-1) |
| RV-34 | Decision | Date-only consent: FR-EVT-08 rewritten (at most two "See again" picks, private, results at window close, one-sided picks deleted). The friends path is deferred (OOS-21). EC-45 withdrawn, EC-44 kept | FR-EVT-08, RV-05, EC-44, EC-45, AC-22 | F04 | Proposed | Owner (AP-1) |
| RV-35 | Decision and new requirement | Previews limited to first name, age band, one chosen line and intent, visible only to confirmed tablemates from the reveal to window close (FR-EVT-06 rewritten). Add SEC-21 (visibility by role and stage) | FR-EVT-06, FR-PRO-04, SEC-03 | F04 | Proposed | Owner (AP-1) |
| RV-36 | Decision | Seating rule: FR-EVT-05 rewritten (hard constraints H1–H4, reciprocal in both directions, single-gender opt-in). FR-EVT-03 rewritten (wait order, stable tie-break, position and reason, no referral credit, no guarantee). The employer avoid-list goes to OOS-20. AC-21, EC-43 and EC-48 rewritten. HD-06 recommendation updated | FR-EVT-03, FR-EVT-05, AC-21, EC-43, EC-48, HD-06, IR-28 | F05; E1 | Proposed | Owner (AP-1) |
| RV-37 | Decision and new requirement | Booking rule: FR-EVT-02 rewritten (12-hour hold; cutoff at the reveal; restore or refund exactly once; a late success is refunded; platform cancellation; a safety exception). FR-EVT-04 narrowed. Add SEC-22 (conservation invariants). A labelled simulated checkout only (RV-08 amended). AC-20, EC-46 and EC-47 rewritten | FR-EVT-02, FR-EVT-04, FR-MON-03–07, CON-09, AC-20, EC-46, EC-47 | F07; E3 | Proposed | Owner (AP-3) |
| RV-38 | Decision and new requirement | The public demo is synthetic-only, with a new sandbox per login, a persona switcher, a scoped clock and reset, 7-day expiry and no global privileged action. FR-DEM-02, FR-DEM-05, FR-DEM-06 and FR-DEM-07 amended. Add FR-DEM-11 (optional pair link). RV-06 amended (no verified email). FR-ACC-01 is not applicable to the public demo (OOS-23). AC-17 and AC-24 rewritten. Appendix E sets replaced | FR-DEM-02, FR-DEM-05–07, FR-ACC-01, IR-03, IR-04, IR-29, SEC-09, AC-17, AC-24 | F06, F08; E0, E2 | Proposed | Owner (AP-3) |
| RV-39 | Correction and decision | FR-SAF-03's legal statement corrected (Applied in v0.3). FR-SAF-11 rewritten: never seated together; interim restriction by severity; review and appeal; no hold triggered by report counts. AC-23 rewritten. LR-20 stays a launch gate with a checklist | FR-SAF-03, FR-SAF-11, AC-23, LR-07, LR-20 | F12; MeitY FAQ [W81] | Applied (FR-SAF-03); others proposed | Owner (AP-1) |
| RV-40 | Pilot design | H1–H7 revised with cohorts, windows of 6 weeks plus 30 days of follow-up, a date-only north star, hesitancy measured among self-identified hesitant members, and safety measured by access and response rather than report counts. RV-30 is preserved | IR-13, FR-GRO-04 | F11 | Proposed (launch) | Owner (AP-1) |
| RV-41 | Acceptance | AC-19–AC-28 restated as PRODUCT_THESIS.md v0.2 AC-T1–AC-T10, mapped to the review's set A1–A8: 3 testers; a behaviour comparison as the primary differentiation test, with perception as secondary; warm and cold load measured; monitoring, not a guarantee. NFR-USE-01's fit criterion follows AC-T1 | AC-12, AC-19–AC-28, NFR-USE-01, NFR-AVL-03, HD-21 | F14 | Proposed | Owner (AP-1) |
| RV-42 | Decision | Go-to-market: a consent-first eLitmus channel that stays hypothetical until authorised; no recruiter or employer access; no employer-sponsored tables; no referral queue credit; an open opt-in community as the fallback | IR-19, IR-20, IR-24, FR-GRO-02, ASM-11, ASM-17 | F13 | Proposed | Owner (AP-1) |
| RV-43 | Correction | Data inventory applicability (photos, location, employer and diet not collected; picks deleted at window close; demo sandboxes). The diet field is removed from RV-07 | §10.1, DR-01, DR-02 | F15 | **Applied in v0.3** (§10.1) | — |
| RV-44 | Correction | Copy: no "guaranteed"; "verified" only as "verified (simulated)" in the demo; a working-name note; no eLitmus marks or affiliation claim | LR-14, IR-25, FR-DEM-04 | F16 | Applied in PRODUCT_THESIS.md v0.2 | — |
| RV-45 | Correction | Research and evaluation claims qualified: simulations are conditional; the benchmark is sampled one-to-one pairing, not constrained allocation; asking prices are not purchases | — (documents) | F09 | Applied in PRODUCT_RESEARCH.md and SOLUTION_EVALUATION.md v0.2 | — |
| RV-46 | Reprioritisation | NFR-QA-01 (automated invariant tests) SHOULD to MUST, because AC-T2–AC-T6 depend on them | NFR-QA-01 | F07, F14 | Proposed | Owner (AP-1) |

### 4.2 Rewritten and new rows (proposed)

**Events and tables (replacing the v0.1 proposals in §2.1 with the same IDs).**

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-EVT-01 | Tables are scheduled events with a date, start and end time, area cluster, language, six seats and a price. In the public demo, fictional venues and tables are seeded in every sandbox. An admin console is a launch item. A venue's address is shown only to confirmed attendees, from the reveal (SEC-20). | A member without a confirmed seat cannot obtain a venue address through the interface or the API (test). | MUST | S-14, S-17; FR-DIFF-01 |
| FR-EVT-02 | Booking follows PRODUCT_THESIS.md §4.7: a request; a 12-hour hold when seated; confirmation by the free first-table credit or by a labelled simulated payment of ₹299; free cancellation until the reveal (24 hours before); nothing restored after that or for a no-show; full restore or refund on platform cancellation; a late or duplicate success refunded and never seated; a safety exception for blocks after the reveal. | AC-T2 passes; SEC-22 holds. | MUST | S-16, F-08; FR-MON-04, FR-MON-07 |
| FR-EVT-03 | Members not seated see their queue position and one stated reason. The order is longest wait first, with a stable hash tie-break. Payment, referrals and sign-up order never change it, and no seat is guaranteed. | Queue order and reasons agree with the reference rule in tests (AC-T3); no paid or referral input exists. | MUST | S-11, S-17; IR-28, FR-MAT-06, FR-MAT-07 |
| FR-EVT-04 | A no-show forfeits the seat or credit. Members see the rule before confirming. Pausing booking after repeated no-shows is a launch rule. | The rule is shown and applied (test). | SHOULD | S-16; FR-MON-04 |
| FR-EVT-05 | Seating forms tables of 4–6 that satisfy H1–H4 (PRODUCT_THESIS.md §4.6): active adult members at the chosen slot, area and language; no blocked, repeat or reporter–subject pair; at least two reciprocal candidates for every member, by gender and age in both directions; single-gender tables only with every member's opt-in. Balanced six-seat tables are preferred. Cancellations refill from the waitlist, else keep a smaller valid table, else cancel and restore. | AC-T3 passes (fixtures and an exhaustive comparison; no trivial empty pass). | MUST | S-19, S-24; FR-MAT-01, FR-MAT-02 |
| FR-EVT-06 | Each table moves through requested, seated (hold), confirmed, revealed (24 hours before), checked in, picks open and results. From the reveal until the window closes, confirmed tablemates see each other's first name, age band, one chosen line and intent, and nothing else. There are no photos, surnames, employers or contact details. Conversation cards are available at the table. | Visibility by stage is tested (AC-T4); a sandbox's clock moves only that sandbox (AC-T6). | MUST | S-24, S-35; IR-04, FR-PRO-04 |
| FR-EVT-07 | Attendance is confirmed by a host check-in, which is simulated in the demo. Only checked-in attendees can pick or be picked. | A member who did not check in cannot pick or be picked (test). | MUST | S-17; FR-MAT-03 |
| FR-EVT-08 | Within 24 hours of the end, each attendee may privately mark up to two tablemates "See again". At window close, each mutual pair becomes exactly one match and messages unlock. One-sided picks are shown to no one and deleted. Picks can be changed until the close and are refused after it. A block by either person voids picks between them. | AC-T4 passes on every row of the truth table. | MUST | S-19, S-24; FR-MAT-03, FR-MAT-04 |
| FR-EVT-09 | A match offers a second-meet suggestion. | Deferred (fallback C1); messages cover the next step. | SHOULD | S-24; FR-DIFF-02 |
| FR-EVT-10 | A host role sees tonight's tables and check-in status, with no access to answers, picks or messages. | Role permissions tested at launch (SEC-09). | SHOULD | S-17; FR-ACC-07 |
| FR-EVT-11 | (Deferred to OOS-19.) Booking two seats for a member and a friend. | Not in the D2-lite submission. | SHOULD | S-17, S-24; FR-GRO-02 |

**Safety, security and demo.**

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-SAF-11 | Attendees can report a tablemate's in-person conduct from the results screen. The two are never seated together again. For high-severity categories (sexual content or harassment, impersonation, threats or imminent danger, a suspected minor), the content is hidden and the account restricted from new seats and messages within 1 minute, pending human review with appeal. A number of reports alone never triggers a hold. | AC-T5 passes. | MUST | S-17; IR-10 |
| SEC-20 | Venue addresses and table times are disclosed only to confirmed attendees, and only from the reveal. A member's area cluster is never shown to anyone who is not a tablemate. (Unchanged from v0.1.) | Requests before the reveal, or from anyone not confirmed, are refused (test) | MUST | S-17; FR-EVT-01 |
| SEC-21 | Visibility follows PRODUCT_THESIS.md §4.4 by role and stage. No member, host, moderator or admin can read any pick. Moderators see messages only when they are attached to a report. | AC-T4 passes | MUST | S-17; FR-EVT-06, FR-EVT-08 |
| SEC-22 | Seat capacity is never exceeded (holds plus confirmed). Each member has at most one active booking per table. Every credit restore and simulated refund happens exactly once. A kept simulated payment always has a seat. All writes are idempotent. | AC-T2 passes; the E3 invariants hold after every operation in randomised tests | MUST | S-16, S-17; FR-MON-07, FR-EVT-02 |
| FR-DEM-11 | An owner of a sandbox can create a single-use, persona-specific pair link, so that a second browser can join as the other persona. | Reuse and wrong-persona use are refused (AC-T6) | SHOULD (cut first, S1) | S-32; IR-01 |

**Changes to existing rows (v0.3 text; v0.2 text kept in the change log).**

| ID | Current (v0.2) | Proposed |
|---|---|---|
| FR-DEM-02 | Two paired personas, played with two browsers or a private window | A persona switcher inside one sandbox lets one evaluator play both sides. A pair link (FR-DEM-11) is optional |
| FR-DEM-05 | Reset on demand and on a schedule; evaluators separated "where practical" | Every login opens a new sandbox. Reset and delete act on that sandbox only. Sandboxes unused for 7 days are deleted. No global reset exists |
| FR-DEM-06 | Fast-forward for demo personas only (SHOULD\*) | Stage controls move only the caller's sandbox clock (MUST, as RV-16 proposed) |
| FR-DEM-07 | One-click demo sign-in, plus credentials in the README | Published synthetic demo logins on the landing page, in the README and beside the hosting link, plus one-click entry; each opens a new sandbox |
| FR-ACC-01 | Register with a verified contact method | Not applicable to the public demo (OOS-23). An optional in-sandbox walkthrough with made-up details (S2). Real sign-up needs probe E5 |
| AC-17 | Reset all personas within 30 minutes; daily scheduled reset | Reset or delete one sandbox within 1 minute; sandboxes unused for 7 days are deleted (REQUIREMENTS.md v0.3 row) |
| AC-19–AC-28 | PRODUCT_THESIS.md v0.1 AC-T1–AC-T10 | PRODUCT_THESIS.md v0.2 §12.3 AC-T1–AC-T10 (AC-19 = AC-T1 … AC-28 = AC-T10) |
| AC-12 | Name at least three differences | Superseded by AC-27 = AC-T9 (a behaviour comparison as primary; a perception check as secondary) |
| NFR-USE-01 | 3 minutes from a demo persona; 7 minutes from a fresh sign-up | 3 minutes from the interactive landing page to a mutual result and a sent message, for 3 testers (AC-T1). There is no fresh sign-up in the public demo |
| NFR-QA-01 | SHOULD | MUST (RV-46) |

**Edge cases (amended), out of scope and assumptions (new).**

| ID | Text | Trace |
|---|---|---|
| EC-43 | Two people who know each other are about to share a table. Either can block the other (a safety exception after the reveal, at no cost) or cancel free before the reveal. There is no employer avoid-list. | FR-EVT-05, FR-SAF-01 |
| EC-44 | The window closes and someone made no picks: nothing is shown and no reminder is sent after the close. (Unchanged.) | FR-EVT-08 |
| EC-45 | Withdrawn: there are no friend picks in D2-lite (RV-34). | — |
| EC-46 | A venue cancels on the day: members are told at once, every seat is restored or refunded exactly once, and priority is kept. | FR-EVT-02, SEC-22 |
| EC-47 | A member blocks a tablemate after the reveal but before the table: the blocker is released at no cost, the table is re-validated or refilled, and the blocked person is not told why. | FR-SAF-01, FR-EVT-02 |
| EC-48 | Cancellations leave a table invalid (someone with fewer than two candidates): refill from the waitlist, else keep a smaller valid table, else cancel, restore and keep priority (about 1 table in 10 in E1). | FR-EVT-05, FR-EVT-03 |
| OOS-19 | "Bring a friend" (FR-EVT-11) and a second format. Revisit after the pilot. | S-24 |
| OOS-20 | An employer avoid-list and any employer, college or diet fields (data minimisation). | S-17 |
| OOS-21 | A friends path (friend picks and connections). Revisit after the pilot, with explicit two-sided friend consent. | S-14 |
| OOS-22 | Payment-provider test mode in the public demo (unless probe E6 passes). | S-16, S-44 |
| OOS-23 | Real sign-up, account recovery and email in the public demo (unless probe E5 passes). | S-32, S-35 |
| ASM-22 | Behaviour in a pilot: about 50% weekly participation, 10% cancellation before the reveal, 85% show-up. If wrong, waits, table cancellations and contribution move (E1; stress_economics.py). | S-11 |

### 4.3 Scope classes of the proposed rows

Same classes as REQUIREMENTS.md §0.6 (from `tools/scope_classes.py`).

| ID | Class | In the D2-lite submission | Reason |
|---|---|---|---|
| FR-EVT-01 | B | Adapted | Fictional venues and tables seeded per sandbox; an admin console is a launch item |
| FR-EVT-02 | B | In | Request, hold, confirm, cancel, platform cancellation (E3) |
| FR-EVT-03 | B | In | Wait-ordered queue with position and reason (E1) |
| FR-EVT-04 | C | Adapted | A no-show forfeits the seat or credit; the 30-day pause is launch-only |
| FR-EVT-05 | B | In | Hard constraints H1–H4 (E1) |
| FR-EVT-06 | B | In | Lifecycle, and previews limited by stage |
| FR-EVT-07 | B | Adapted | Simulated host check-in |
| FR-EVT-08 | B | In | Date-only private picks, revealed at window close |
| FR-EVT-09 | C | Deferred | Second-meet planner; messages cover it (fallback C1) |
| FR-EVT-10 | D | Launch | Host role |
| FR-EVT-11 | C | Deferred | 'Bring a friend' (OOS-19) |
| FR-SAF-11 | B | In | In-person conduct reports; never seated together again |
| LR-20 | D | Launch | In-person events: launch checklist |
| SEC-20 | B | In | Venue and time disclosed to confirmed attendees only, from the reveal |
| SEC-21 | B | In | Visibility by role and stage; picks unreadable by anyone (AC-T4) |
| SEC-22 | B | In | Capacity and exactly-once restore and refund invariants (E3; AC-T2) |
| FR-DEM-11 | C | In | Optional pair link (S1), cut first |

### 4.4 Which approval covers which revision

| Approval | Covers | Not covered (already applied, or the owner's own decision) |
|---|---|---|
| AP-1 (adopt D2-lite) | RV-03–RV-05, RV-07, RV-10–RV-18, RV-21–RV-26 as amended, RV-33–RV-36, RV-39–RV-42, RV-46 | RV-01, RV-02, RV-30 (owner facts and decisions); RV-31, RV-32, RV-43–RV-45 (source-driven corrections, applied) |
| AP-2 (hours and target) | RV-28 (target 6 Dec) and the must-list sizing | — |
| AP-3 (the demo boundary) | RV-06, RV-08, RV-09, RV-19, RV-20 as amended, RV-37, RV-38 | — |
| Withdrawn or superseded | RV-27 (defaults), RV-29 (two formats) | — |
