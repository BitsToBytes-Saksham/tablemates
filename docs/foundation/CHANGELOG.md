# Changelog: product foundation

Material changes, with their reasons. Finding IDs (F01–F16) are from the Gate A review; RV-, PD- and AP- IDs are in the documents named. The previous versions are kept in version control: the documents as reviewed are at git tag **`gateA-reviewed`** (commit 6c70756), and this remediation is the commit tagged **`gateA-remediation`**. Run `git diff gateA-reviewed gateA-remediation -- <file>` to see any change line by line.

## 30 Nov 2026: Gate A remediation

### Product direction

- **D2 is refined to D2-lite. It is not replaced.** The core is unchanged: meet first at a small hosted table, then match only if both want to. The changes:
  - one format: a hosted café table of six, about 90 minutes;
  - date-only, consent-first picks, with no contact of any kind without a mutual pick;
  - explicit seating and booking rules;
  - a synthetic-only public demo.
- **Why:** F02–F08. Probes E1–E3 passed.
- **Rescoring:** D2-lite ranks first in 77% of correlated draws (SOLUTION_EVALUATION.md §12.2).
- **Proposed, not adopted.** It needs AP-1–AP-3, and there is no default on silence.
- **The reviewer's alternative** (a single curated mixer, D7) was evaluated and not adopted (REMEDIATION_REPORT.md §4).

### PRODUCT_THESIS.md, v0.1 to v0.2 (rewritten)

- **Added:**
  - §4.4 consent: a pick truth table and role-and-stage visibility;
  - §4.5 lifecycle and timings;
  - §4.6 seating and queue rules, with the H1–H4 constraints, expected waits and honest limits on inclusion;
  - §4.7 booking, credit and simulated-payment rules;
  - §4.8 the public demo boundary;
  - §4.9 safety and reports, with precise legal timings;
  - §6.3, how differentiation is tested;
  - must-list sizing M1–M12, with a cut order (§8).
- **Changed:**
  - the thesis paragraph and the differentiation section, which now state the Timeleft overlap feature by feature (F02);
  - the value proposition, with no guarantees (F16);
  - the journeys, with evaluator entry by sandbox (F06, F08);
  - the business model, with 0–6 paid seats, host-cost sensitivity, the short-side cap, and run-rate against contribution against profit (F10);
  - go-to-market, with a consent-first channel kept hypothetical and an open opt-in fallback (F13);
  - metrics and H1–H7, with cohorts, windows and safety measured by access and response (F11);
  - AC-T1–AC-T10, harmonised and mapped to the review's A1–A8 (F14);
  - approvals AP-1–AP-3, with no defaults (F15).
- **Removed** from the MVP (moved to §9 non-goals):
  - the Friends and Pass picks and friends connections (F04);
  - the coffee-for-four and dinner formats, and "bring a friend" (F03);
  - the four-seat pack;
  - Razorpay test mode (F07);
  - three shared persona sets and the nightly global reset (F06);
  - real sign-up and email in the demo (F08);
  - the employer avoid-list (F05);
  - referral queue credit and employer-sponsored tables (F13);
  - the admin console and metrics dashboard (F03);
  - the claims "pairing a million members takes seconds" and "within three weeks" (F09).

### SOLUTION_EVALUATION.md, v0.1 to v0.2

- **Added:**
  - §12, the Gate A re-evaluation:
    - D2 against D2-lite;
    - correlated rescoring;
    - the reviewer's alternative;
    - the probe results;
    - capability sizing against capacity;
    - corrected capacity, no-show and money figures;
    - validation against the brief;
  - PD-25–PD-30;
  - risks R16–R19.
- **Changed, marked in place as "(Gate A: …)":**
  - the header and the decision summary;
  - §6.6, the benchmark qualified (F09);
  - §7.3, PoCs revised (the 5 h 15 min total noted; PoC-1, PoC-3 and PoC-6 dropped or replaced);
  - §7.4, superseded by §12.5;
  - R5, R10 and R11;
  - PD-01, PD-03–PD-06, PD-09–PD-11, PD-13–PD-16, PD-18, PD-20, PD-22 and PD-23;
  - approvals, with no defaults.
- **Kept as the v0.1 record:** §1–§11, the original scores and the original sensitivity results.

### PRODUCT_RESEARCH.md, v0.1 to v0.2

- **Added:**
  - §5.6, the closest competitor feature by feature;
  - sources W76–W83, all fetched 30 Nov 2026: Timeleft ×5, the MeitY FAQ, Supabase and Vercel.
- **Changed:**
  - finding 6: Timeleft's singles tables, follow-up and Bengaluru listing (F02);
  - finding 11: the Vercel clause was not re-verifiable today;
  - the Timeleft row in §5.3: "mutual Connect chat" withdrawn;
  - §6: the Kanoria and Saban, Lee and Niederle and benchmark rows qualified (F09);
  - O-6–O-9: O-7 downgraded, O-8 withdrawn for dating (F13);
  - §9: the chemistry claim bounded and asking prices labelled;
  - §10: the safety gap measured by access and response, not report counts;
  - §7: the Dating Bill is not a safe harbour.
- **Unchanged:** every other finding and source.

### REQUIREMENTS.md, v0.2 to v0.3

Only corrections that come from the sources or the law. Every previous wording is quoted in the row it changed.

- **Source corrections (E0, F01):**
  - §2 provenance, with stored captures;
  - ER-02 and ER-03 (explain in writing; the in-product parts are derived, IR-06 and IR-08);
  - ER-11 (published synthetic demo logins, a sandbox per login);
  - CON-02 ("not expected to spend", not "expected not to spend");
  - CON-12, AMB-02, Q-02 and Q-06.
- **Legal precision (F12):** FR-SAF-03's 2-hour statement is limited to the Rule 3(2)(b) categories.
- **Reprioritised:** IR-08 from MUST to SHOULD (F03, E0).
- **Added (F03, F15):**
  - §0.6 and Appendix G: scope classes A–D and applicability for all 234 requirements. 27 of the 156 v0.2 MUST rows are outside the submission, each with a reason;
  - the §10.1 applicability column.
- **Aligned with the Gate A proposals, marked as proposals:** CON-09, HD-06, HD-11, HD-13, AC-17, NFR-QA-01, the Appendix E note and the §17.2 definition of done.
- **Regenerated:** the §0.5 counts and the §21 matrix, by `trace_check.py`.
- **No requirement was deleted.**

### REQUIREMENTS_REVISIONS.md, v0.1 to v0.2

- **Added:**
  - §4: RV-31–RV-46;
  - rewritten FR-EVT-01–FR-EVT-11 and FR-SAF-11;
  - new SEC-21, SEC-22 and FR-DEM-11;
  - amended EC-43–EC-48;
  - new OOS-19–OOS-23 and ASM-22;
  - scope classes for the proposed rows;
  - an approval-coverage table.
- **Changed:**
  - status notes on the amended RV-03–RV-30;
  - RV-27 withdrawn, since there are no defaults (F15);
  - RV-29 superseded by RV-33;
  - RV-30 marked as the owner's own decision;
  - §3 no longer says "every MUST stands" (F15).

### New documents and artefacts

- **REMEDIATION_REPORT.md:** the disposition of all 16 findings, with the evidence, closure status and blocking status for each, and the self-review.
- **VALIDATION_MATRIX.md v0.2:** generated from the reviewer's matrix by `tools/build_validation_matrix.py`. It has 251 rows, and separate specification and runtime status columns. No product row is marked as tested.
- **CHANGELOG.md:** this file.
- **`sources/`:** captures of the brief and form, 30 Nov 2026.
- **`review/`:** copies of the reviewer's three documents, unchanged.
- **`experiments/gateA/`:** probes E0–E3, stress tests, rescoring and scope arithmetic, with run records (README.md). This is disposable feasibility code, not product code.
- **`tools/`:** `scope_classes.py`, `build_validation_matrix.py` and `consistency_check.py`.

### Not changed

- **`experiments/` v0.1 scripts and outputs** (`matching_sim.py`, `tables_sim.py`, `score_directions.py`, `unit_economics.py` and their JSON). They are kept as the v0.1 record. The Gate A reviewer reproduced them, and new runs are kept separately in `experiments/gateA/`.
- **`tools/trace_check.py` and `tools/lint_md.py`.**
- **The owner's decisions:** Saksham is the owner; the deadline is 7 Dec 2026; there are no interviews before submission.
- **The original problem statement.** Its register is verified, not altered.
