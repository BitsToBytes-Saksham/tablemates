# Solution evaluation: "Reinvent the Dating App" (eLitmus assignment)

> Six product directions, compared on the brief's own terms, with two toy-model experiments, a check of every free service the build would rely on, and the decisions that follow. Evidence references such as [W12] point to PRODUCT_RESEARCH.md §11. Requirement IDs point to REQUIREMENTS.md.

| Field | Value |
|---|---|
| Document | SOLUTION_EVALUATION.md |
| Version | 0.2 (Gate A remediation, 30 Nov 2026). v0.1 is preserved at git tag `gateA-reviewed`; §1–§11 are kept as the v0.1 record, with Gate A corrections marked, and §12 is new |
| Date | 29 Nov 2026 (v0.1); 30 Nov 2026 (v0.2) |
| Owner | Saksham |
| Submission deadline | 7 Dec 2026 (owner). Interview 15 Dec 2026 |
| Recommendation | **D2-lite**: D2 narrowed to one format, date-only consent-first picks and a synthetic-only demo (§12). It is proposed, not adopted: it needs owner approval AP-1, AP-2 and AP-3 and there is no default |
| Confidence | Moderate. D2-lite ranks first in 77% of draws when shared uncertainties are sampled together, and ahead of D1 in 80% (§12.2). Its core hypotheses are untested with real users. E1–E3 show its rules are feasible; E4 (hosting) has not been run |
| Reproducibility | v0.1: `experiments/matching_sim.py`, `tables_sim.py`, `score_directions.py`, `unit_economics.py` (unchanged). Gate A: `experiments/gateA/` (E0–E3 probes, stress tests, rescoring, scope budget), with run records in its README |

## Contents

- [1. Decision summary](#1-decision-summary)
- [2. How the directions were evaluated](#2-how-the-directions-were-evaluated)
- [3. The six directions](#3-the-six-directions)
- [4. Gates and scores](#4-gates-and-scores)
- [5. Sensitivity of the ranking](#5-sensitivity-of-the-ranking)
- [6. Experiment: matching mechanisms in a skewed pool](#6-experiment-matching-mechanisms-in-a-skewed-pool)
- [7. Technical and resource feasibility](#7-technical-and-resource-feasibility)
- [8. Risk register](#8-risk-register)
- [9. Why the alternatives were not chosen](#9-why-the-alternatives-were-not-chosen)
- [10. Decision log](#10-decision-log)
- [11. Validation against the brief](#11-validation-against-the-brief)

---

## 1. Decision summary

> **Gate A update (30 Nov 2026).** The independent review failed v0.1 at Gate A and recommended keeping and refining D2. After checking its evidence (REMEDIATION_REPORT.md), the recommendation is now **D2-lite**:
>
> - one hosted café table format;
> - "See again" picks only, revealed at window close, with no contact of any kind unless mutual;
> - an explicit seating rule with no guarantee;
> - an explicit booking rule;
> - a synthetic-only public demo with a new sandbox per login.
>
> Section 12 holds the rescoring, the reviewer's alternative, the probe results and the capability sizing. Sections 1–11 below are the v0.1 record, with Gate A corrections marked "(Gate A:" where a v0.1 statement was wrong or is superseded.

**Recommended:** D2, a dating product for verified members of the eLitmus 2020–23 cohort in which the first "date" is a curated, balanced table of six at a public venue, followed by private, scarce, mutual picks that unlock contact and a second meeting.

**Why, in four lines.**
1. It attacks the biggest pains directly: matches that never become meetings, women's overload and safety fears, and men's invisibility (PRODUCT_RESEARCH.md §4.3).
2. It does not depend on predicting chemistry, which research says cannot be done from profiles [W47, W49]. In the toy model its outcomes hold up even when the questionnaire predicts nothing, while every profile-based mechanism collapses (§6).
3. It uses what eLitmus uniquely has: a verifiable cohort and a channel to reach it (S-09).
4. It earns from outcomes people already pay for in Bengaluru (a seat at a table), not from visibility boosts that Indian users resist [W23, W33, W34].

**What would reverse it.** If the table format proves operationally impossible (no venues, chronic no-shows), or if the first real sign-ups show that the cohort's women will not book group tables with strangers (H3, H7), the fallback is D1 (weekly curated introductions with women choosing from three). The picks, matching, chat and safety code is shared, so the fallback costs a mode, not a rewrite. (Gate A: D1 stays the conceptual fallback only. It is not built in parallel, and it would need its own estimate.) (§9).

**What it is not.** The table format itself is not new: Timeleft runs friendship tables of 4–6 in 250+ cities and Dine O'Clock already blends dating and friendship at tables of six [W29, W36]. Bengaluru also already has singles-only tables of six or seven [W66]. The case for D2 rests on the combination this cohort needs and eLitmus can supply, not on inventing the format (§3.2, PRODUCT_THESIS.md §6).

**Re-checked on 29 Nov** after two new facts: the owner cannot run user interviews before the deadline, and hesitant or introverted people may avoid group tables. Fresh evidence (PRODUCT_RESEARCH.md finding 12) shows that structured stranger tables do attract introverts and people new to a city, often as regulars [W68, W73], and that Indian singles are moving towards low-pressure first meetings [W69, W70, W71]. The local singles tables lower the novelty further, but they also confirm that people pay for the format in Bengaluru. **The recommendation stands**, with three changes: a shorter coffee-for-four format, more structure at the table, and "bring a friend" as the first Tier 2 item (PD-23). Validation moves from interviews into the product (PD-24).

---

## 2. How the directions were evaluated

1. **Long list.** Twelve ideas were screened against the brief and the evidence (§3.1).
2. **Six viable directions** were described along the twelve dimensions the owner asked for (§3.2).
3. **Gates.** Pass or fail on five conditions that the brief makes non-negotiable (§4.1).
4. **Weighted criteria.** Eight criteria scored 1–5 with written anchors, so that a score means the same thing for every direction (§4.2).
5. **Sensitivity.** Five weight sets, 20,000 random weightings, single-score drops and an adversarial rescoring (§5).
6. **Experiment.** A toy model of five matching mechanisms, run on the same simulated population (§6).
7. **Feasibility.** Every service the build would rely on was checked for limits, terms and maturity, and each uncertain point got a proof of concept with a pass condition (§7).

### Criteria and anchors

| Criterion | Weight (base) | 1 means | 3 means | 5 means | Evidence basis |
|---|---|---|---|---|---|
| C1 Problem fit | 0.20 | Addresses none of pains P1–P9 | Addresses some | Directly addresses P1–P6, the most severe | PRODUCT_RESEARCH.md §4.3 |
| C2 Differentiation | 0.15 | A Tinder or Hinge feature set | A different loop, but common among alternatives | Different from every known alternative in ways users notice | §5.3 there; ER-05, ER-07 |
| C3 Skew handling | 0.15 | Worsens overload or invisibility | Neutral | Allocates exposure fairly by design | [W45, W48]; §6 here |
| C4 eLitmus leverage | 0.10 | Uses no eLitmus asset | Uses the channel only | Needs eLitmus's trust and channel; hard to copy | S-08–S-10 |
| C5 Monetisation when users won't pay | 0.10 | Depends on subscriptions or paid visibility | Plausible, unproven | Earns on outcomes people demonstrably pay for | F-08; [W23, W33, W39] |
| C6 Safety and privacy | 0.10 | Increases exposure | Standard controls | Safety comes from the structure itself | P4, P5; IR-10 |
| C7 Feasible by 7 Dec, solo, ₹0 | 0.15 | Cannot be done | Feasible with cuts and proofs of concept | Comfortably feasible | §7 |
| C8 Testability | 0.05 | Success cannot be measured | Measurable only after launch | Core metric measurable in the demo and a small pilot | IR-13 |

Problem fit carries the most weight because the brief's first test is whether the product solves a real problem for this population (S-21–S-24). Feasibility and differentiation share second place because a direction that cannot be built by 7 Dec, or that reads as a clone, fails the submission outright (ER-05, ER-09).

---

## 3. The six directions

### 3.1 Long list and early screening

| Idea | Kept? | Reason |
|---|---|---|
| Weekly curated introductions | Yes (D1) | Simple, safe, testable |
| Small-group tables, then private picks | Yes (D2) | Strongest fit with findings 1–8 |
| No-chat one-to-one dates, pay per date | Yes (D3) | Proven outcome-based model abroad [W39, W40] |
| Family-in-the-loop dating towards marriage | Yes (D4) | Fits Indian norms for some users |
| AI matchmaker | Yes (D5) | The obvious 2026 idea; must be evaluated fairly |
| Friends-first cohort groups | Yes (D6) | Strong on loneliness (P8) |
| Activity cohorts (treks, workshops, sports) | No | A harder-to-run variant of D2 with less conversation; incumbents already do it [W19, W20] |
| Speed-dating events | No | A rotation format at mixers; D2 is the curated version; Thursday Events already does mixers [W37] |
| Friend-vouching ("my friends recommend you") | No | Needs users to recruit friends, which is where Grouper struggled [W42]; privacy risk |
| Slow dating by letters or voice notes | No | Still online-first; does not address P1 or P5 |
| Video-first speed dating | No | Noii shut its video product to focus on live meet-ups [W64] |
| Matching on eLitmus test scores | No | Repurposes assessment data (LR-13, HD-17) and has no evidence of working [W49] |

### 3.2 The six viable directions, on the twelve requested dimensions

Each table answers the same twelve questions so the directions can be compared row by row.

**D1. Weekly curated introductions** (variants: one mutual introduction a week; or women choose from three suggestions)

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Cuts choice overload (P2, P3) and gives men exposure (P6). Still online-first, so P1 (no meeting) and P5 (fakes) are only partly addressed |
| Users and value | Busy professionals who want few, considered introductions |
| Alignment with the brief | Passes, but resembles Hinge's daily "Most Compatible" pick, so the clone test is borderline (AC-12) |
| Differentiation | Low. Curated daily or weekly picks exist widely |
| Technical complexity | Low: profiles, a weekly batch job, accept or decline, chat |
| Feasibility by 7 Dec | High |
| Data and infrastructure | Profiles, a questionnaire, a scheduler, chat |
| Effort and operating cost | About 60 hours to build (judgement), because the components it shares with D2 (accounts, onboarding, chat, safety, legal pages, demo tooling) dominate; near-zero running cost |
| Reliability, security, privacy | Standard profile and photo risks; batch job must be idempotent |
| Dependencies and risks | Outcomes depend heavily on the questionnaire predicting attraction, which research doubts [W47]; in the toy model it does worst when prediction is poor (§6) |
| Testability | Easy: acceptance rate per introduction |
| Overengineering risk | Temptation to build an elaborate "compatibility" model that evidence says won't work [W49] |

**D2. Verified small-group tables, then private picks** (the recommendation)

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Meeting happens first (P1, P2); women get a public, group, hosted setting and no unsolicited contact (P3–P5); every seated man is seen in person by three women (P6); intent is declared up front (P7); the group format helps people new to the city (P8); members pay for an evening, not for visibility (P9) |
| Users and value | Verified early-career professionals, many new to the city: "meet real people like you, safely, this week" |
| Alignment with the brief | Strong. It is a dating product whose core loop inverts the apps' "match, chat, maybe meet" (S-23, S-24), uses eLitmus's assets (S-09) and earns from outcomes (S-16, F-08) |
| Differentiation | High against Tinder and Hinge. Moderate against stranger-table products: the format exists [W29, W36]; the combination does not, as far as this research found (§1, PRODUCT_THESIS.md §6) |
| Technical complexity | Moderate: events and bookings, a seating algorithm with constraints, a table lifecycle, scarce double-blind picks, chat, payments, and demo time travel |
| Feasibility by 7 Dec | Feasible with the tiered plan and cut-line in §7.4; the tightest of the viable options |
| Data and infrastructure | Members, venues, events, tables, seats, picks, matches, messages, reports, payments. Small data volumes. No media storage, because there are no photos |
| Effort and operating cost | About 69 hours for the core tier, 86 with extras (§7.4). In a real launch the main cost is operations (venues and hosts), not infrastructure |
| Reliability, security, privacy | No photos or exact location reduces the attack surface; contact only after a mutual pick (HD-16). New risks are physical: no-shows and conduct at the table |
| Dependencies and risks | Venues and hosts in a real launch; the long side's waitlist; the unproven willingness of women, and of hesitant or introverted members generally, to attend; overlap with Timeleft, Dine O'Clock and Bengaluru singles tables (§8) |
| Testability | Strong: show-up rate, share of tables with a mutual pick, second meetings per 100 attendees, waitlist time by gender (PRODUCT_THESIS.md §12) |
| Overengineering risk | Building venue marketplaces, host payouts or a sophisticated seating optimiser. All are non-goals for the MVP |

**D3. No-chat one-to-one dates, pay per date** (a Breeze-like model for India)

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Strong on P1 (every match is a date) and P9 (pay per outcome); weak on P5, because a stranger met only through a profile is met alone |
| Users and value | Decisive daters tired of chatting |
| Alignment with the brief | Good; clearly not a Tinder or Hinge clone, but close to Breeze [W39] |
| Differentiation | Moderate in India; low globally |
| Technical complexity | Moderate: availability matching, venue booking, payments, no-show handling |
| Feasibility by 7 Dec | Feasible with cuts |
| Data and infrastructure | Profiles with photos (for recognition), availability, venues, bookings, payments |
| Effort and operating cost | About 65 hours; a real launch needs venue partners |
| Reliability, security, privacy | Photos are needed so people can find each other, so photo moderation and screenshot risk return (FR-PRO-02) |
| Dependencies and risks | Women's willingness to meet strangers one-to-one without chatting first is the crux (INF from P4, P5); skew remains in the daily selection |
| Testability | Strong: dates held, no-show rate |
| Overengineering risk | Scheduling optimisation across venues |

**D4. Family-in-the-loop dating towards marriage**

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Addresses intent (P7) for marriage-minded users; does little for P1–P6 |
| Users and value | Members whose families expect involvement |
| Alignment with the brief | Weak: drifts toward matrimony (OOS-14), which Info Edge's Jeevansathi already serves [W25] |
| Differentiation | Low: matrimony sites already involve families |
| Technical complexity | Moderate: a second role with delegated, consent-scoped access |
| Feasibility by 7 Dec | Feasible |
| Data and infrastructure | Profiles plus family-member accounts and permissions |
| Effort and operating cost | About 62 hours |
| Reliability, security, privacy | High privacy risk: third parties see members' data; consent must cover both |
| Dependencies and risks | Many 24–29-year-olds want to date before involving family (INF); risk of alienating them |
| Testability | Moderate |
| Overengineering risk | Permission models |

**D5. AI matchmaker** (an AI interviews members, writes profiles, proposes matches and coaches conversations)

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Weak: its core promise is better prediction, which the evidence does not support [W47, W49]; does not address P1, P4 or P5 |
| Users and value | Curious early adopters |
| Alignment with the brief | Passes, but "AI matchmaking" is where incumbents are already heading, so it is not a challenge to convention (S-23) |
| Differentiation | Low and short-lived |
| Technical complexity | High: prompting, evaluation for bias and safety (FR-AI-01–FR-AI-07), fallbacks, cost control |
| Feasibility by 7 Dec | Low at ₹0: free Gemini usage may be reviewed by humans and used for training, and its terms say not to submit personal information [W61]. A paid API breaks the zero-spend expectation (S-44) |
| Data and infrastructure | An LLM provider, prompt and output logs, evaluation sets |
| Effort and operating cost | About 75 hours; running cost grows with every member |
| Reliability, security, privacy | Prompt injection, hallucinated claims about people, sensitive data leaving to a third party, IT Rules labelling (LR-08) |
| Dependencies and risks | Provider terms and quotas; model behaviour changes |
| Testability | Hard: quality of AI advice is subjective |
| Overengineering risk | Very high |

**D6. Friends-first cohort groups** (new joiners in a city meet in small groups; romance may follow)

| Dimension | Assessment |
|---|---|
| Problem–solution fit | Strong on P8 (loneliness), reasonable on P4 and P5; romance becomes incidental |
| Users and value | People new to a city |
| Alignment with the brief | **Fails the gate:** the brief asks for a dating app (S-13, S-14, ER-01) |
| Differentiation | Moderate: Timeleft and StepOut are friendship-framed [W30, W35] |
| Technical complexity | Moderate |
| Feasibility by 7 Dec | Feasible |
| Data and infrastructure | Similar to D2 |
| Effort and operating cost | About 62 hours |
| Reliability, security, privacy | Similar to D2 |
| Dependencies and risks | Weak monetisation for friendship [W28 shows a subscription model abroad; untested in India] |
| Testability | Moderate |
| Overengineering risk | Community features (feeds, groups) |

Effort figures are the author's judgement for one developer using AI coding help. They are compared with each other, not promised.

---

## 4. Gates and scores

### 4.1 Gates

| Gate | D1 | D2 | D3 | D4 | D5 | D6 |
|---|---|---|---|---|---|---|
| G1 It is a dating product (ER-01) | Pass | Pass | Pass | Pass | Pass | **Fail** |
| G2 Not a Tinder or Hinge clone (ER-05, ER-07) | Borderline | Pass | Pass | Pass | Borderline | Pass |
| G3 Buildable solo by 7 Dec at ₹0 (S-44, CON-03) | Pass | Pass with cuts | Pass with cuts | Pass | Borderline (needs a paid AI tier or synthetic data only) | Pass |
| G4 One evaluator can see the whole loop in one sitting (IR-01, IR-04) | Pass | Pass with time travel | Pass with time travel | Pass with two personas | Pass | Pass |
| G5 Legally and safely operable at demo scale (S-17) | Pass | Pass | Pass with care (one-to-one meetings) | Pass with care (third-party access) | Pass with care (AI rules) | Pass |

D6 is excluded from the recommendation but its friendship path is borrowed by D2 (§9).

### 4.2 Scores

| Direction | C1 Fit | C2 Diff | C3 Skew | C4 eLitmus | C5 Money | C6 Safety | C7 Feasible | C8 Test | **Base total** |
|---|---|---|---|---|---|---|---|---|---|
| **D2 Tables, then private picks** | 5 | 4 | 4 | 5 | 4 | 4 | 3 | 4 | **4.15** |
| D6 Friends-first groups (fails G1) | 4 | 3 | 4 | 5 | 2 | 4 | 4 | 3 | 3.70 |
| D1 Weekly curated introductions | 3 | 2 | 3 | 4 | 2 | 4 | 5 | 4 | 3.30 |
| D3 No-chat one-to-one dates | 4 | 3 | 2 | 3 | 5 | 2 | 3 | 4 | 3.20 |
| D4 Family-in-the-loop | 3 | 2 | 2 | 3 | 3 | 2 | 4 | 3 | 2.75 |
| D5 AI matchmaker | 2 | 2 | 2 | 3 | 3 | 2 | 2 | 3 | 2.25 |

### 4.3 Why each contested score is what it is

| Score | Reasoning |
|---|---|
| D2 C1 = 5 | Addresses P1–P8 directly through structure (§3.2) |
| D2 C2 = 4, not 5 | Different loop from Tinder and Hinge, but stranger tables exist and one app already mixes dating in [W29, W36] |
| D2 C7 = 3 | The most moving parts of the viable options; needs time travel, payments and a seating algorithm (§7.4) |
| D1 C2 = 2 | Curated daily or weekly picks are common, including at Hinge |
| D1 C7 = 5 | Fewest moving parts and lowest delivery risk. Its hours are not much lower than D2's, because shared components dominate, so 5 is generous; scoring it 4 would only widen D2's lead |
| D3 C5 = 5 | Pay-per-date has demonstrated scale abroad: 752,000 dates [W40] |
| D3 C6 = 2 | Meeting a stranger alone, with no chat to vet them first, is the setting Indian women report fearing most (INF from P4, P5) |
| D5 C1 = 2 | Its core promise conflicts with the best evidence on prediction [W47, W49] |
| D6 C5 = 2 | Friendship is harder to charge for, and no Indian evidence of willingness to pay was found |

---

## 5. Sensitivity of the ranking

All figures come from `experiments/score_directions.py`; the output is `experiments/scoring.json`.

| Test | Result |
|---|---|
| Equal weights | D2 4.12, D6 3.62, D1 3.38, D3 3.25, D4 2.75, D5 2.38 |
| Feasibility-heavy (C7 = 0.30) | D2 3.95, D6 3.75, D1 3.65, D3 3.20, D4 3.00, D5 2.25 |
| Differentiation-heavy (C2 = 0.30) | D2 4.15, D6 3.55, D3 3.20, D1 3.05, D4 2.60, D5 2.25 |
| Safety-heavy (C6 = 0.25) | D2 4.15, D6 3.75, D1 3.40, D3 3.00, D4 2.60, D5 2.25 |
| 20,000 random weightings (uniform over all weight vectors) | D2 first in 92.4% of draws, or 93.5% once D6 is gated out; in the gated case D1 is first in 5.7% and D3 in 0.9% |
| D2 loses 1 or 2 points on any single criterion (base weights) | D2 stays first in all 16 cases; the narrowest margin is 3.75 against 3.30 |
| D2 loses 1 point on any two criteria at once | D2 stays first in all 28 combinations |
| **Adversarial rescoring**: D2 marked down on fit, differentiation, feasibility and testability (4, 3, 2, 3) **and** D1 marked up on fit, differentiation and monetisation (4, 3, 3) | **D1 3.75 beats D2 3.60** |

**Reading.** The recommendation is robust to weights and to any single misjudgement. It flips only if a sceptic is right about D2's weakest points and an optimist is right about D1's at the same time. The proofs of concept and the first two build days test the feasibility half of that condition before much is spent; the demand half can only be tested by real sign-ups. That is why D1 is kept as the fallback mode (§9).

---

## 6. Experiment: matching mechanisms in a skewed pool

### 6.1 Question

In a pool where women are about 30% (PRODUCT_RESEARCH.md finding 1), how do different mechanisms distribute effort and exposure, and how much do their outcomes depend on the platform's ability to predict attraction?

### 6.2 Model (all behaviour is assumed)

- 10,000 people, 30% women; heterosexual pairs only, to stress-test the dominant skew (the product itself supports all orientations).
- Each person has an 8-item questionnaire vector and a latent desirability. A person's utility for someone else is half desirability and half pairwise compatibility, plus noise.
- **Predictive validity (rho).** The platform sees only questionnaire similarity. The compatibility people actually experience is `rho × similarity + √(1−rho²) × a hidden pair-specific term`. Base case rho = 0.3, with 0 and 1 as bounds, because pair-specific desire was essentially unpredictable before meeting in [W47].
- Thresholds are set so that men like 50% and women 15% of random profiles. In-person selectivity is unknown, so tables were also run with women picking 30% of the men they meet.
- One week per run; one random seed per configuration. With 3,000 women, sampling error on a share is about ±1–2 points, so smaller differences mean nothing.

| Mechanism | What it represents |
|---|---|
| A Open feed | Status quo: browse 140 profiles, like freely, review up to 100 inbound likes |
| B Capped feed | As A, with at most 35 likes a week |
| C Curated one-to-one | D1, first variant: one introduction a week, chosen by similarity; both must accept |
| D Women choose from three | D1, second variant: each woman sees three suggestions, each man is shown to one woman, she sends interest to up to two, he accepts or not |
| E Tables | D2: each woman attends one table a week; tables seat three women and three men; men are seated at random or by similarity; after the table, everyone makes private date picks (at most two) about the three people of the other sex they met; mutual picks are matches |

### 6.3 Results, base case (rho = 0.3)

"Matches" mean different things in each mechanism: a mutual like in A and B, a mutual acceptance in C and D, a mutual pick after meeting in E. So match counts are not compared across A–B and C–E. Load, exposure and concentration are comparable.

| Metric | A Open feed | B Capped feed | C Curated 1:1 | D Women choose from 3 | E Tables, random seating | E Tables, similarity seating |
|---|---|---|---|---|---|---|
| Inbound likes per woman, median | 165 | 68 | — | — | — | — |
| Women receiving more likes than they can review | 76% | 33% | 0% | 0% | 0% | 0% |
| Likes to women that are never seen | 44% | 22% | — | — | — | — |
| Evaluations per woman per week | 231 profile reviews | 203 | 1 | 2.3 | 3 people met in person | 3 |
| Men who are seen at all that week | Each appears in about 60 women's feeds, but likes concentrate (next row) | As A | 43% introduced | 100% shown to one woman | 43% seated | 43% seated |
| Concentration of men's matches (Gini) | 0.47 | 0.46 | — | — | — | — |
| Women with a mutual outcome | not comparable | not comparable | 21% | 39% | 27% | 37% |
| Men with a mutual outcome | not comparable | not comparable | 9% | 20% | 11% (26% of those seated) | 15% (35% of those seated) |
| Tables with at least one mutual date pick | — | — | — | — | 60% | 73% |
| Attendees making at least one date pick | — | — | — | — | 63% | 72% |

If women in person pick 30% of the men they meet instead of 15%, tables with random seating give 44% of women a mutual pick and 83% of tables at least one; similarity seating gives 55% and 90%.

### 6.4 Dependence on predictive validity

Share of women with a mutual outcome in one week:

| rho (how well the questionnaire predicts attraction) | C Curated 1:1 | D Women choose from 3 | E Tables, random | E Tables, similarity |
|---|---|---|---|---|
| 0.0 (predicts nothing) | 10% | 23% | 27% | 27% |
| 0.3 (base case) | 21% | 39% | 27% | 37% |
| 1.0 (predicts perfectly) | 61% | 79% | 27% | 56% |

### 6.5 Sex ratio and fairness over time

| Women's share | 26% | 30% | 40% | 50% |
|---|---|---|---|---|
| A: 90th-percentile inbound likes per woman | 324 | 266 | 171 | 114 |
| C: men with a mutual outcome per week | 7.5% | 8.7% | 13.6% | 20.1% |
| D: men with a mutual outcome per week | 19.4% | 19.5% | 19.4% | 21.0% |
| Balanced tables: share of men who can be seated each week if every woman attends weekly | 35% | 43% | 67% | 100% |
| The same if women attend every other week | 18% (a seat every 5.7 weeks) | 21% (every 4.7 weeks) | 33% (every 3 weeks) | 50% (every 2 weeks) |

Over six weeks with priority for whoever has waited longest:

| Week | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| C: men introduced at least once | 43% | 78% | 97% | 100% | 100% |
| E: men seated at least once | 43% | 86% | 100% | 100% | 100% |
| C: men with at least one mutual outcome | 8% | 17% | 24% | 30% | 39% |
| E: men with at least one mutual pick (women pick 15%) | 11% | 22% | 30% | 37% | 47% |
| E: the same if women pick 30% | 18% | 37% | 49% | 57% | 69% |

### 6.6 Runtime

Pairing 100,000 users took 0.55 s and 1,000,000 users 8.07 s (3.78 s to build candidates, 4.28 s for greedy matching) on a 2-vCPU, 7 GB machine. Table formation for one city-evening involves hundreds of people, not millions. **Compute is not a constraint at eLitmus scale** (demonstrated, toy benchmark).

> **Gate A correction (F09).** This benchmark is sampled one-to-one greedy pairing over a truncated candidate graph. It is not constrained table allocation, it does not guarantee stability, and it is not a production throughput figure. Constrained seating was probed separately in E1 (§12.4). The reference search there is correct on every fixture and random pool, but it hit its search limit on 6% of unseated member-weeks in a 200-member simulation. A production allocator therefore needs better pruning or a solver, which is an architecture choice.

### 6.7 What the experiment does and does not show

**Shows (structure, robust to the assumptions):**
- Open feeds overload women and hide men by construction: three in four women get more likes than they can review, and 44% of likes to women are never seen. Caps help but do not fix it.
- **Exposure for the long side is capped by the short side's participation in any balanced format**: with 30% women attending weekly, at most 43% of men can be seated or introduced in a week. Only a better women's share moves this ceiling, which makes women's acquisition (H3) the biggest lever.
- **Tables are robust to bad prediction.** Random-seated tables give the same outcomes whatever rho is, because people judge each other in person. Profile-based mechanisms (C, D) collapse when the questionnaire predicts little. Evidence suggests real predictive validity is low [W47, W49], which is the region where tables do as well as or better than the alternatives.
- Rotation by waiting time seats every man within three weeks in this setting.

**Does not show:**
- Real outcomes. Every behavioural parameter is assumed, including like rates and how selective people are in person.
- That tables beat curated introductions. When prediction is decent (rho ≥ 0.3), women choosing from three suggestions does better in the model. The model is also generous to C and D: it lets people judge true compatibility from a profile as well as they could in person. If meeting reveals more than a profile, which is the premise of D2, the model understates tables.
- No-shows, awkward tables, strategic behaviour, cost or time. A table costs an evening; a profile review costs seconds.

**Use in the thesis.** The experiment justifies three design choices: seat by constraints and fairness, not by a "compatibility score" (PD-05); rotate the long side by waiting time (PD-15); and treat the women's share as the key growth metric (H3). It also calibrates H1: the model's 60% of tables with a mutual pick at base selectivity means the thesis's 25% floor is conservative.

---

## 7. Technical and resource feasibility

The architecture is deliberately not finalised. This section establishes what is possible at ₹0 by 7 Dec, what has actually been demonstrated, and what must be proven first.

### 7.1 Services checked (29 Nov 2026)

| Need | Candidate | Verified facts | Terms that matter | Risk for this project | Source |
|---|---|---|---|---|---|
| Database, auth, row-level security | Supabase Free | 500 MB database, 1 GB storage, 5 GB egress, 50,000 monthly active users, 2 active projects; paused after a week of low database activity, restorable for 90 days | Free plan; pausing rules | A pause during the evaluation window; avoided by generating activity through API calls, which Supabase's own docs describe | [W52, W53] |
| Auth email | Supabase default sender | Sends only to the project team's addresses and is not meant for production; about 2 messages an hour | — | Sign-up by evaluators would fail without a custom SMTP sender. With custom SMTP the default limit is 30 new users an hour, adjustable | [W54, W55] |
| Realtime chat | Supabase Realtime | 200 concurrent connections and 2M messages a month on Free | — | Ample for evaluators | [W63] (secondary) |
| Transactional email | Resend Free | 3,000 emails a month, 100 a day | Needs a verified sending domain | Domain setup at ₹0 is unproven (PoC-1) | [W62] |
| Frontend hosting | Vercel Hobby | Free | **Non-commercial personal use only** | The demo earns nothing and is a personal assignment, which reads as personal non-commercial use (INF); a real launch would need a paid plan | [W59] |
| Backend hosting (if a separate server is used) | Render Free | Sleeps after 15 minutes idle and takes about a minute to wake; free Postgres expires after 30 days, then a 14-day grace period | Staff discourage keep-alive pings | A one-minute first load would fail IR-02 and NFR-AVL-03; **not suitable for the evaluated app** | [W56, W57] |
| Alternative database | Neon Free | Scales to zero after 5 minutes idle; up to 100 projects | — | Wake-up latency unmeasured | [W58] |
| Payments | Razorpay test mode | Available as soon as sign-up completes; integration can start without KYC; test keys begin `rzp_test_` | Live mode needs KYC (not needed) | Account sign-up itself is unproven for this owner (PoC-3) | [W60] |
| AI (only if adopted) | Gemini API, free use | Content may be used to improve Google's products and read by human reviewers; the terms say not to submit personal information | Additional terms | Rules out AI on member data at ₹0; consistent with PD-17 (no AI) | [W61] |

### 7.2 Theoretical versus demonstrated

| Capability | Status | Evidence | What is still needed |
|---|---|---|---|
| Matching compute at 1M users | **Demonstrated** (toy benchmark, this session) | §6.6 | Nothing for the MVP |
| Behaviour of mechanisms in a skewed pool | **Demonstrated in a toy model only** | §6 | Real data from a pilot |
| Seating algorithm respects all constraints | Theoretical | Standard greedy fill with hard constraints (INF) | Property-based tests (PRODUCT_THESIS.md AC-T3) |
| Email sign-up to any address at ₹0 | Documented by vendors, not demonstrated | [W54, W55, W62] | PoC-1 |
| Realtime chat on the free tier | Documented, not demonstrated | [W63] | PoC-2 |
| Test-mode checkout with server-side signature check | Documented, not demonstrated | [W60] | PoC-3 |
| Database stays awake until 22 Dec | Documented approach, not demonstrated | [W53] | PoC-4 |
| First load fast after idle | Plausible for static or edge hosting, not measured | [W59] | PoC-5 |
| Per-persona-set time travel | Theoretical | Design only | PoC-6 |
| H1–H7 (people book, attend, pick, pay, return) | **Untested** | Secondary evidence only | Funnel data from the first real sign-ups; a pilot after submission |

### 7.3 Proofs of concept (Day 0–1, about 5 hours in total)

> **Gate A update.**
>
> - The six timeboxes below sum to 5 h 15 min, not 5 h.
> - PoC-1 (email) and PoC-3 (payment-provider test mode) are dropped. The public demo has no real sign-up and uses a labelled simulated checkout (PD-27, PD-18 revised).
> - PoC-4 and PoC-5 are folded into E4.
> - PoC-6 is replaced by the per-login sandbox model, which E2 proved. Its fallback, "one shared timeline", is withdrawn because it breaks isolation.
> - PoC-2 is optional, because polling is acceptable.
>
> See §12.4.

| PoC | Question | Pass condition | Timebox | Fallback if it fails |
|---|---|---|---|---|
| PoC-1 Email | Can sign-up confirmation reach ordinary inboxes at ₹0? | Confirmation emails reach a Gmail and an Outlook address within 2 minutes through a custom SMTP sender | 60 min | Another free SMTP provider; as a last resort, new sign-ups stay in a "pending" state that cannot interact, and evaluators use personas |
| PoC-2 Realtime | Does chat feel live on the free tier? | Two browsers exchange messages in under 1 s | 45 min | 3-second polling, which FR-MSG-04 allows as graceful degradation |
| PoC-3 Payments | Does a test purchase work end to end? | Server creates an order, test checkout completes, the signature is verified on the server, and the seat is confirmed exactly once on retries | 90 min | A simulated gateway behind the same interface (an HD-08 option), clearly labelled |
| PoC-4 Keep-alive and reset | Will the demo survive idle periods? | A scheduled job touches the database and resets demo data daily, and its runs are logged | 30 min | Manual reset plus a documented restore; or move the database to Neon |
| PoC-5 Cold start | Is the first visit fast? | First meaningful paint within 3 s from a fresh browser after 30 minutes idle | 30 min | Static landing page served separately, with a wake-up indicator for the app |
| PoC-6 Time travel | Can one persona set fast-forward without affecting others? | Advancing set A's table leaves sets B and C unchanged | 60 min | One shared timeline with a "demo in progress" notice (weaker for IR-03) |

### 7.4 Effort against time available

> **Gate A update.** Superseded by §12.5. The tiers below never fitted 42 hours. Tier 1 (69 h) exceeded even the 48 hours obtainable by building on the deadline day, and the "core-loop" fallback (about 50 h) still had no buffer. D2-lite's must-list is sized at 26–40 h, with a midpoint of 33 h, against 42 h.

Time available: 30 Nov to 6 Dec (7 days), with 7 Dec as buffer. Hours per day are unknown (approval AP-2): **10 hours a day gives about 70 hours; 6 hours a day gives about 42.** Estimates are judgement for one developer using AI coding help, and Days 1–2 will calibrate them.

| # | Component | Tier | Hours |
|---|---|---|---|
| 1 | Repository, hosting, schema, auth with email and password, roles, admin kill switches and audit log, seed framework | 1 | 7 |
| 2 | Proofs of concept 1–6 | 1 | 5 |
| 3 | Landing page with the thesis and the 3-minute path; legal pages (terms, privacy, guidelines, grievance, refunds) | 1 | 4 |
| 4 | Onboarding: age gate, notices and consent, profile with editing and per-answer visibility, 8-question quiz, simulated eLitmus verification | 1 | 6 |
| 5 | Venues and events (seeded by admin), booking with a free credit, waitlist, cancellation | 1 | 5 |
| 6 | Test-mode payment for paid seats | 1 | 4 |
| 7 | Seating algorithm with tests | 1 | 4 |
| 8 | Table lifecycle, pre-table reveal, check-in code, demo fast-forward | 1 | 5 |
| 9 | Picks (date, friends, pass), mutual reveal, matches and friend connections | 1 | 5 |
| 10 | Chat with report and block (polling first, realtime if PoC-2 passes); second-meet planner, minimal | 1 | 5 |
| 11 | Safety: block, online and in-person reports, auto-hold, moderation queue, grievance tickets | 1 | 5 |
| 12 | Account deletion and data summary | 1 | 2 |
| 13 | Demo personas A, B and C, nightly reset, evaluator guide | 1 | 3 |
| 14 | Tests, security self-review (OWASP), smoke test | 1 | 4 |
| 15 | README, decision records, disclosure, journey log, form answers | 1 | 5 |
| | **Tier 1 total (must ship)** | | **69** |
| 16 | Realtime chat upgrade | 2 | 2 |
| 17 | Email notifications (booking, reveal, picks open, match) | 2 | 3 |
| 18 | Referral codes and waitlist priority | 2 | 2 |
| 19 | Admin metrics page (funnel and safety) | 2 | 3 |
| 20 | Share-my-plan with a trusted contact; employer avoid-list | 2 | 2 |
| 21 | Labelled demo responders in chat | 2 | 2 |
| 22 | PWA manifest and installability | 2 | 1 |
| 23 | "Bring a friend": two seats booked together and kept together by the seating algorithm | 2 | 2 |
| | **Tier 2 total (if time allows)** | | **17** |

The coffee-for-four format needs no extra build: it is an event with four seats, a daytime slot and a shorter end time.

**Plan by available time.** The arithmetic is tight, and that is the main reason AP-2 is an approval.

| Hours a day until 6 Dec | Hours available | What fits |
|---|---|---|
| About 10 | About 70 | Tier 1 (69 hours), with Tier 2 only if ahead: build item 23 (bring a friend) first, then the rest, cutting in the order 22, 21, 20, 19, 18, 17, 16 |
| About 8 | About 56 | Tier 1 with four simplifications (about 62 hours): the simulated gateway instead of Razorpay (saves about 2.5 hours), polling chat only, a minimal moderation queue (about 2 hours) and short legal pages (about 1 hour). The remaining gap comes out of the 7 Dec buffer |
| About 6 | About 42, plus 6 on 7 Dec | A **core-loop tier** of about 50 hours: the simplifications above, evaluators use personas while new sign-ups stay pending if email is not proven (PoC-1), and a one-line second-meet suggestion instead of the planner. That is still about 2 hours more than is available, with no buffer, so at 6 hours a day the plan only works with a few longer days or by cutting the friends path. D1 is not a rescue: it shares most components, so a comparably simplified D1 would still need about 47 hours |

**Rule:** if the end of Day 2 is more than 4 hours behind plan, drop Tier 2 entirely and move to the next row down.

### 7.5 How the recommendation responds to changed assumptions

| Assumption | If it changes to | Effect |
|---|---|---|
| Deadline 7 Dec | Earlier than 4 Dec | The core-loop tier at most; even then D1 saves little, because shared components dominate. A much earlier deadline would favour a smaller D1 |
| About 10 hours a day | About 6 | The core-loop tier, which still runs about 2 hours over with no buffer (§7.4); direction unchanged, because D1 would not be meaningfully faster |
| Women about 30% of members | 40% or more | D2 improves: men wait about 3 weeks or less between seats even if women attend every other week |
| | 20% or less | Men's waits pass 5 weeks; add friends tables for the long side and consider D1's "women choose from three" mode alongside |
| eLitmus allows verification and brand use | eLitmus refuses | D2 loses its leverage advantage (C4 5→3, C2 4→3), scoring 3.80; still first. Verification falls back to a work-email domain |
| Zero spend | A small budget allowed | Enables a paid host and SMS codes; does not change the direction |
| Owner's fastest stack is TypeScript | It is Django or another server framework | PoC-5 becomes critical, because the obvious free Python hosts sleep (Render) [W56] |
| In person, women pick about 15% of men they meet | Much lower | Fewer mutual picks per table; H1 may fail; switch on D1's mode within the same codebase |

---

## 8. Risk register

L = likelihood, I = impact (H, M, L).

| # | Risk | L | I | Mitigation | Early signal |
|---|---|---|---|---|---|
| R1 | Seen as a copy of Timeleft, Dine O'Clock or Bengaluru singles tables [W66] | M | H | Name the inspirations openly; make the differences visible in the product (verified cohort, intent-labelled balanced seating, scarce two-type picks, second meet); extend the clone test (AC-12) to them | Interview or review feedback |
| R2 | Evaluators do not "get" an offline product in an online demo | M | H | A 3-minute guided path that starts just after a table; fast-forward; a short landing-page story | Owner's dry run with two friends |
| R3 | Scope overrun | H | H | Tiers, cut-line and the Day 2 rule (§7.4) | Behind plan on Day 2 |
| R4 | A free tier fails during evaluation (pause, cold start, email limits) | M | H | PoCs 1, 4 and 5; external uptime check (NFR-AVL-02) | PoC results |
| R5 | Men on the waitlist get frustrated | H (launch) | M | Rotation by waiting time, honest wait estimates, friends tables, referral priority; measure (H5) | Waitlist time by gender (Gate A: friends tables and referral priority are removed. The mitigation is the explained queue with no guarantee; at 30% women, expect about 4.7 weeks between seats.) |
| R6 | No-shows | M | M | Paid seats; a free credit is lost on a no-show; two no-shows pause booking | Show-up rate (H2) |
| R7 | A safety incident at a table (launch) | L | H | Public venues, a host, verified members, in-person reports with immediate exclusion, safety centre; legal review before launch | Reports per 100 attendees |
| R8 | eLitmus declines brand or data use | M | M | Standalone brand; work-email verification fallback | Answer to Q-03 |
| R9 | An incumbent copies the format (Tinder already runs Events) | M | M | The moat is the verified cohort and local operations, not the feature [W16, W20] | Incumbent launches in India |
| R10 | Real strangers sign up on the public demo | H | M | New accounts stay pending and pre-moderated; demo notice (FR-DEM-09) | Non-demo sign-ups (Gate A: the risk is retired for the public demo. There is no real sign-up; each login opens a synthetic sandbox, PD-27.) |
| R11 | Test-mode payment integration stalls | L | M | Simulated gateway fallback (PoC-3) | PoC-3 (Gate A: the risk is retired. The checkout is a labelled simulation, PD-18 revised; a provider test mode is E6, conditional.) |
| R12 | In-person legal obligations are missed | M | M | The platform sells no food or alcohol; cancellation terms before payment; legal review before launch | Review |
| R13 | Group dating fails again, as Grouper did | M | H | Curate strangers instead of asking users to bring friends; verify; test H1 in a pilot [W42] | H1 |
| R14 | All hypotheses are still untested at submission | H | M | Present them as hypotheses with measures built into the product. There will be no interviews before submission (owner's constraint, PD-24), so say so plainly and point to the evidence | — |
| R15 | Hesitant or introverted members sign up but never book a first table | M | H | Structure instead of pressure: tablemates and an end time known in advance, conversation cards, a shorter coffee-for-four format, bring a friend; measure the first-booking rate (H7) [W68, W70] | First-booking rate below 50% |
| R16 | (Gate A) Timeleft or another operator launches singles tables in Bengaluru (its Bengaluru page lists only Wednesday dinners today [W78]) | M | H | Compete on consent-first follow-up and an explained queue, not on the format; be candid in the submission (PRODUCT_THESIS.md §6) | A competitor's Bengaluru listings |
| R17 | (Gate A) eLitmus declines the channel or verification | M | H | The thesis is written as conditional. The fallback is an open opt-in community. The ranking holds when refusal is likely (§12.2), but the commercial case weakens | Answer to Q-03 |
| R18 | (Gate A) Members seeking someone of the same gender are rarely seated at pilot density (E1) | H (launch) | M | Opt-in same-gender tables; an honest waitlist reason; no claim of full inclusion; design eligibility with those communities before a broader launch | Waits by group |
| R19 | (Gate A) A table is cancelled after cancellations because no valid refill exists (about 1 in 10 in E1) | M | M | Refill from the waitlist in queue order; restore credits and keep priority; a density rule | Table cancellation rate |

---

## 9. Why the alternatives were not chosen

| Direction | Main reason | What D2 borrows from it |
|---|---|---|
| D1 Weekly curated introductions | Low differentiation and dependence on prediction that the evidence doubts; borderline clone test | Kept as the **fallback mode**: women choose from three suggestions, using the same picks, match and chat code |
| D3 No-chat one-to-one dates | Meeting a stranger alone without vetting is a hard sell for women here (INF); needs photos; skew remains | Pay per outcome; prepayment as a commitment device [W39] |
| D4 Family-in-the-loop | Drifts to matrimony, already served; privacy risks | Nothing in the MVP |
| D5 AI matchmaker | Evidence against prediction; free-tier terms rule out personal data; high complexity | Nothing in the MVP; AI stays a development tool, disclosed (HD-19) |
| D6 Friends-first groups | Not a dating app (fails G1) | The friendship path: a "Friends" pick and friends connections |

---

## 10. Decision log

Product decisions taken here, so that they are not left open merely because the brief is open (as the owner asked). Each will become a short decision record (ADR) in the repository. "Revises" points to REQUIREMENTS_REVISIONS.md.

| ID | Decision | Rationale | Revises |
|---|---|---|---|
| PD-01 | Direction D2, working name "Tablemates" **(Gate A: refined to D2-lite, §12.1. Same working name.)** | §4, §5, §6 | RV-03 |
| PD-02 | Segment: verified eLitmus 2020–23 cohort, launching in Bengaluru in two neighbourhood clusters | Major IT hub with a paying stranger-dinner scene [W33, W34]; density beats breadth | RV-04 |
| PD-03 | Intent: serious dating by default, plus an explicit friends path **(Gate A: serious dating only in the MVP; the friends path is deferred (F04).)** | Finding 4 [W12]; lowers exposure under the Dating Bill | RV-05 |
| PD-04 | Tables of six (four to six allowed), typed by who is looking for whom; balanced for the type **(Gate A: tables are no longer typed. A generic rule applies: every member has at least two reciprocal candidates; balance is preferred; single-gender tables need opt-in (F05, E1).)** | Balanced exposure (§6.5); inclusion (HD-06) | RV-03 |
| PD-05 | Seat by hard constraints (type, stated age ranges, area, language, blocks, previous tablemates, employer avoid-list) and fairness; quiz similarity is only a tie-break; no compatibility score is shown **(Gate A: the employer avoid-list is removed. Language becomes an attribute of the event. Hard constraints H1–H4 are in PRODUCT_THESIS.md §4.6.)** | §6.4 and [W47, W49] | RV-03 |
| PD-06 | After a table: per tablemate, "See again (date)" (at most two), "Friends" or "Pass"; double-blind; revealed when the window closes; date with friends becomes a friends connection; any pass shows nothing **(Gate A: only "See again" (at most two). There are no Friends or Pass picks and no implied friend connection. One-sided picks are deleted at close (F04).)** | Scarce signals [W46]; fewer options, more considered choices [W50] | RV-03 |
| PD-07 | No photos anywhere in the MVP | People meet in person; removes photo moderation, intimate-image and screenshot risks | RV-12 |
| PD-08 | No private contact before a mutual pick between people who attended the same table; chat then stays open, with gentle prompts to plan a second meeting (no countdown) | HD-16; avoids false urgency (Appendix D) | RV-13 |
| PD-09 | Second meet: suggest a one-to-one coffee at public venues, or "next table together" (both are seated at the same upcoming table) **(Gate A: the second-meet planner is deferred; messages cover the next step (fallback C1).)** | Continuity (O-7); a lower-pressure second meeting | RV-03 |
| PD-10 | Verification: simulated eLitmus account link in the demo; consented link at launch with no scores shared; work-email fallback **(Gate A: no verified email in the demo, and the badge is labelled simulated. At launch, a cohort token proves eligibility only, not identity, age or record (F08).)** | O-2; HD-04, HD-17 | RV-06 |
| PD-11 | No caste, religion, income or photo fields; diet optional and used only to choose venues; orientation required for seating and kept private **(Gate A: no diet field in the MVP (data minimisation).)** | HD-05; SPDI treats sexual orientation as sensitive | RV-07 |
| PD-12 | Area clusters only; the venue is revealed 24 hours before, to booked attendees only | No GPS needed; FR-MAT-08 and SEC-04 become not applicable | RV-14 |
| PD-13 | First table free; then about ₹299 a seat including taxes, or four seats for ₹999 with no auto-renewal; no subscriptions; no paid visibility **(Gate A: the four-seat pack is deferred. ₹299 is for the seat only; meals are paid to the venue.)** | O-5; Bengaluru price points [W33, W34]; F-08 | RV-08 |
| PD-14 | Commitment: free cancellation until 24 hours before; a no-show forfeits the seat or credit; two no-shows pause booking for 30 days **(Gate A: the cutoff is at the reveal (24 h before). The two-no-show pause is launch-only. There is a safety exception for blocks after the reveal (F07).)** | No-shows [W32] | RV-09 |
| PD-15 | Long side waitlisted with priority by waiting time, plus referral credit; honest wait estimates; no gender-based pricing; no paying to jump the queue **(Gate A: no referral credit. The tie-break is a stable hash. Position and reason are shown. Nothing is guaranteed (F05, F13).)** | §6.5; FR-MAT-07; fairness | RV-15 |
| PD-16 | Safety: a host at every table; in-person conduct reports that immediately keep the two people apart in future seating; automatic hold after two independent reports; trusted-contact sharing (Tier 2) **(Gate A: no automatic hold after two reports. Interim restriction depends on severity, with review and appeal, and no 24/7 claim (F12).)** | IR-10; P4, P5 | RV-17, RV-18 |
| PD-17 | No AI features in the product | [W47, W49, W61]; scope | RV-10 |
| PD-18 | Razorpay in test mode end to end, with a simulated fallback **(Gate A: a labelled simulated checkout only. A provider test mode is optional later (E6) (F07).)** | HD-08; PoC-3 | RV-08 |
| PD-19 | Standalone working brand; demo footer says it is a concept built for the eLitmus assignment, not an eLitmus service | HD-03 pending eLitmus | RV-11 |
| PD-20 | Three persona sets, one-click sign-in, per-set fast-forward, nightly reset; seeded venues are fictional **(Gate A: replaced by per-login sandboxes, a persona switcher, an optional pair link, a sandbox clock and reset, and 7-day expiry. Nightly global reset is withdrawn (F06).)** | IR-01, IR-03, IR-27 | RV-19, RV-20 |
| PD-21 | Responsive web app; PWA manifest in Tier 2; no native apps | S-30 | — |
| PD-22 | Architecture not finalised; default candidate TypeScript with Supabase, subject to AP-2 and the PoCs **(Gate A: no stack is selected and there is no default. Candidates are evaluated at architecture with E4 (F15).)** | §7 | — |
| PD-23 | Low pressure by design: two formats (dinner for six, about two hours; coffee for four, about an hour in the daytime), a fixed end time, conversation cards from tablemates' answers, and "bring a friend" first in Tier 2 **(Gate A: superseded by PD-25 (one format).)** | R15; [W68, W70, W72] | RV-29 |
| PD-24 | No user interviews before submission. The hypotheses are tested by the product's own funnel data from the first real sign-up, including the first-booking rate (H7) | Owner's time; R14 | RV-30 |
| PD-25 | (Gate A) One format: a hosted table of six at a public café, about 90 minutes, early evening or weekend afternoon, with a fixed end time and conversation cards | Scope (F03). Six seats keep two candidates for everyone after one no-show (F09). The low-pressure evidence is vendor-grade [W68, W70, W72] | RV-33 |
| PD-26 | (Gate A) The consent and visibility rules in PRODUCT_THESIS.md §4.4: a pick truth table, role visibility, revocation, and one-sided picks deleted at close | F04 | RV-34, RV-35 |
| PD-27 | (Gate A) The public demo is synthetic-only: published demo logins, a new sandbox per login, no real sign-up, email, payment, venue or eLitmus data | F06, F08; E0, E2 | RV-38 |
| PD-28 | (Gate A) Booking and entitlement rules in PRODUCT_THESIS.md §4.7: a 12-hour hold; cutoff at the reveal; restore or refund exactly once; late success refunded; platform cancellation restores everything | F07; E3 | RV-37 |
| PD-29 | (Gate A) Seating hard constraints H1–H4, queue by wait, reasons shown, refill rules, no guarantee, honest limits on inclusion | F05; E1 | RV-36 |
| PD-30 | (Gate A) Pilot design: 6 weeks of tables with 30-day follow-up; H1–H7 with cohorts and windows; safety measured by access and response, not by report counts | F11 | RV-40 |

### Approvals needed from the owner

> **Gate A change.** v0.1 offered defaults that applied "if you say nothing". These are withdrawn. Nothing below is approved until the owner records accept, modify or reject, with the date and a reason (F15).

| ID | Decision | Why it cannot be taken without you | Recommendation |
|---|---|---|---|
| AP-1 | Adopt D2-lite (PRODUCT_THESIS.md v0.2): one format, consent-first picks, the seating rule with honest limits on inclusion, and a go-to-market stance that keeps the eLitmus channel hypothetical | The brief makes the key decisions yours (S-40), and you will defend them on 15 Dec | Accept |
| AP-2 | Your realistic hours a day from 30 Nov to 6 Dec, your own estimate of M1–M12, target 6 Dec with 7 Dec as buffer. The stack is chosen at architecture | Only you know your hours and speed. The sizing in §12.5 is Claude's, not yours | Accept at about 6 h a day; otherwise apply the cut order in §12.5 |
| AP-3 | The synthetic-only public demo boundary, with simulated checkout and badge, and published demo logins (PRODUCT_THESIS.md §4.8) | It decides what evaluators can and cannot do, and what you claim in the form | Accept |

**Not blocking:** whether eLitmus allows its name, verification and outreach (Q-03, Q-04). The demo is standalone and simulated either way.

---

## 11. Validation against the brief

Checked on 29 Nov 2026 against the brief (the primary source) and REQUIREMENTS.md v0.2.

### 11.1 Explicit requirements

"By design" means the thesis satisfies it; "when built" means it depends on delivering Tier 1; "owner" means only the owner can do it.

| ID | Requirement (short) | How the recommendation meets it | Status |
|---|---|---|---|
| ER-01 | Own a dating app end to end | Dating tables, picks, matches and chat; acquisition, revenue and legal covered in PRODUCT_THESIS.md §10–§11 and LR-20 | By design |
| ER-02 | Show acquisition in the product and in writing | Simulated eLitmus invitation with attribution, waitlist and density rule in the product; GTM plan in writing | By design, when built |
| ER-03 | Show revenue | Paid seats in test mode; the F-08 answer | By design, when built |
| ER-04 | Identify and address legal implications | REQUIREMENTS.md §8 plus LR-20; age gate, notices, consents, grievance and deletion in the product | By design, when built |
| ER-05 | Not a Tinder or Hinge clone | No feed, swiping, profile browsing or messaging before meeting | By design; tested by AC-27 |
| ER-06 | Study the market, find openings, challenge conventions | PRODUCT_RESEARCH.md; the convention challenged is stated in PRODUCT_THESIS.md §1 | Met |
| ER-07 | A genuinely different experience | Different from Tinder and Hinge in the core loop; overlaps with stranger-dinner apps, so the differences are stated openly (PRODUCT_THESIS.md §6) | Met, with risk R1 |
| ER-08 | Reasoning visible | These documents, PD-01–PD-22, and ADRs in the repository | Met; ADRs when built |
| ER-09 | A working product | Tier 1 is a complete working loop | When built |
| ER-10 | Live URL, full link | Free hosting with PoC-5 | When built |
| ER-11 | Logins for evaluators | One-click personas plus README (HD-11), given the form has no credentials field | By design |
| ER-12 | Complete source on GitHub | Public repository (HD-12) | When built |
| ER-13 | Run instructions | README tested by AC-13 | When built |
| ER-14 | Complete the form | Talking points in PRODUCT_THESIS.md appendix; Candidate ID and registered email (IR-26) | Owner |
| ER-15 | Original work, own decisions | No dating codebase reused; AP-1 makes the key decision the owner's | By design; owner |
| ER-16 | Disclose third-party components | README disclosure list, including AI help (HD-19) | When built |
| ER-17 | Web app or PWA | Responsive web app; PWA manifest in Tier 2 | By design |
| ER-18 | Zero cost | Every service in §7.1 has a free tier that fits | By design |
| ER-19 | More than a coding exercise | Market, legal, operations, metrics and GTM covered | Met |
| ER-20 | Ready for the 15 Dec interview | The owner must be able to explain every decision and line of code (IR-15) | Owner |

### 11.2 Implicit MUSTs that this direction puts under stress

| ID | Why it is stressed | How it is met |
|---|---|---|
| IR-01 | The core value happens offline | Seeded tables, fast-forward, and paired personas usable in two windows |
| IR-02 | Evaluators have minutes | The 3-minute path (AC-19) |
| IR-03 | Shared logins | Three persona sets with independent timelines and a reset |
| IR-04 | The table lifecycle is time-based | Fast-forward for demo personas only (RV-16 makes this MUST) |
| IR-06, IR-07 | Monetisation visible, and working when most never pay | A test-mode seat purchase; non-payers cost almost nothing to serve, and revenue comes from repeat attendees, venues and sponsors |
| IR-10 | Offline safety is new territory | In-person conduct reports, hosts, public venues, no contact before mutual interest (FR-SAF-11) |
| IR-19, IR-20 | eLitmus data and brand | Standalone brand, no eLitmus data, simulated verification, consent-first outreach only at launch |
| IR-24 | Cold start | One city, two clusters, the density rule and the pilot sizing in PRODUCT_THESIS.md §11 |
| IR-27, IR-29 | Honest demo data; strangers on a public URL | Labelled synthetic members, fictional venues, pending state and pre-moderation for non-demo accounts |

### 11.3 Coverage of functional MUSTs

A script compared all 60 functional rows marked MUST or MUST\* in REQUIREMENTS.md with PRODUCT_THESIS.md §8 and REQUIREMENTS_REVISIONS.md. The first pass found five rows not yet mapped (FR-PRO-04, FR-NOT-04, FR-PRV-02, FR-PRV-04, FR-ADM-02); all five were added to the MVP table and the effort estimate (§7.4), and a second pass found none missing. Non-functional, legal, security and data MUSTs apply unchanged and sit in Tier 1 components 1, 3, 11, 12 and 14.

### 11.4 The owner's validation checklist

| Check | Result | Where |
|---|---|---|
| No mandatory requirement or constraint is violated | None violated. Two points depend on interpretation or delivery: Vercel Hobby's non-commercial rule (the demo earns nothing) and the deadline (Tier 1 needs about 8–10 hours a day, AP-2) | §7.1, §7.4 |
| No unsupported assumption is presented as fact | Every claim is graded; assumptions are labelled ASM, hypotheses H1–H7, and model outputs SIM | PRODUCT_RESEARCH.md §9 |
| The product is coherent, useful, feasible and well scoped | One loop, tiered delivery, explicit non-goals | PRODUCT_THESIS.md §8–§9 |
| Material decisions have a defensible rationale | PD-01–PD-22, each with evidence | §10 |
| Alternatives were considered fairly | Twelve ideas screened; six assessed on twelve dimensions, five gates and eight criteria; an adversarial rescoring that does flip the result is reported | §3–§5 |
| Findings are supported by evidence | 75 graded sources, with vendor surveys used for direction only | PRODUCT_RESEARCH.md §11 |
| Remaining uncertainties are documented | Theoretical versus demonstrated feasibility, the risk register, research gaps and the hypotheses | §7.2, §8; PRODUCT_RESEARCH.md §10 |

### 11.5 Tensions found, and how they were handled

| Tension | Handling |
|---|---|
| "Genuinely different" (ER-07) against existing stranger-table products | State the overlap openly; differentiate on the combination; extend the clone test (RV-22) |
| A single evaluator (IR-01) against an offline core loop | Seeded tables and per-set fast-forward (PoC-6) |
| Logins in the form (ER-11) against the form's warning about passwords (AMB-02) | One-click personas and the README |
| Verified email (FR-ACC-01) against free email limits | PoC-1; unverified sign-ups stay pending |
| A start-up product against a host's non-commercial free tier | The demo is non-commercial; a real launch needs a paid plan |
| Zero spend (S-44) against AI features | No AI in the product (PD-17) |
| The deadline against the scope | Tiers, a cut-line and the Day 2 rule; AP-2 |
| A public demo against members' privacy | Pending state, pre-moderation and a demo notice (FR-DEM-09) |

> **Gate A.** The rows on verified email and on public-demo privacy are superseded by PD-27: there is no real sign-up in the public demo, and each login opens a synthetic sandbox. The non-commercial free-tier row stands, but its terms must be re-checked under E4. On 30 Nov the fetched Vercel pages did not show the clause recorded on 29 Nov (W59).

---

## 12. Gate A re-evaluation (v0.2, 30 Nov 2026)

The independent review (PRODUCT_REVIEW.md, 30 Nov 2026) failed v0.1 at Gate A with 16 findings, eight of them high, and recommended keeping and refining D2. Every finding was checked against the brief, the evidence and new probes before it was accepted. The dispositions are in REMEDIATION_REPORT.md. This section holds the evaluation work that changed.

### 12.1 From D2 to D2-lite

| Dimension | D2 (v0.1) | D2-lite (v0.2) | Why |
|---|---|---|---|
| Formats | Dinner for six; coffee for four | **One**: a hosted café table of six, about 90 minutes, with a fixed end time | Scope (F03); robustness to no-shows (F09) |
| Picks | See again, Friends or Pass; a mixed pick became a friends connection | **"See again" only**, at most two, private; results at window close; one-sided picks deleted | Implied friend consent (F04) |
| After the table | Chat for matches and friends | Messages for matches only; no group chat; nothing for one-sided interest | F02: this is the clearest difference from Timeleft |
| Seating | Typed tables, balanced per type, employer avoid-list, referral tie-break | Hard constraints H1–H4, reciprocal in both directions; wait-ordered queue with reasons; no guarantee | F05; E1 |
| Booking | Free cancellation to 24 h; Razorpay test mode with a simulated fallback | A 12-hour hold, cutoff at the reveal, exactly-once restore and refund, late success refunded; **simulated, labelled checkout** | F07; E3 |
| Demo | Three shared persona sets, global nightly reset, real sign-up with email (pending) | **Synthetic-only**: a new sandbox per login, scoped clock and reset, no real sign-up, email or payment | F06, F08; E2 |
| Safety | Automatic hold after two reports | Interim restriction by severity, with review and appeal; no 24/7 claim | F12 |
| Growth | Referral queue credit; employer-sponsored friends tables | Neither. A consent-first eLitmus channel, hypothetical; an open opt-in fallback | F13 |

D2-lite keeps the thesis: meet first, then match only if both want to. What it drops are the features that made v0.1 infeasible in the time, contradictory, or reliant on unverified permissions.

### 12.2 Rescoring with correlated uncertainty

The review was right that sampling random weights is not an uncertainty analysis over the scores themselves, and that the scoring errors correlate. The rescoring therefore:

- keeps v0.1's base weights;
- corrects the score vectors (below);
- samples **five shared factors** that move several directions at once;
- adds independent judgement noise (each score one point off with probability 0.15);
- uses 50,000 draws (`experiments/gateA/rescore_correlated.py`, seed 2026).

**Score corrections.** The criteria are fit, differentiation, skew, eLitmus leverage (if eLitmus agrees), money, safety, feasibility and testability.

| Direction | v0.1 | v0.2 | Changes |
|---|---|---|---|
| D2 (v0.1 scope) | 5,4,4,5,4,4,3,4 | 4,3,4,5,3,3,2,4 | Fit 5→4 (a synthetic demo; unproven demand); differentiation 4→3 (Timeleft overlap, verified); money 4→3 (asking prices are not conversion); safety 4→3 (offline risk, solo operator); feasibility 3→2 (69 h against 42 h) |
| **D2-lite** | — | 4,3,4,5,3,3,4,4 | As D2, but feasibility 4: E1–E3 passed and the sizing is 26–40 h against 42 h |
| D1 Weekly curated introductions | 3,2,3,4,2,4,5,4 | unchanged | — |
| D3 No-chat one-to-one dates | 4,3,2,3,5,2,3,4 | 4,3,2,3,4,2,3,4 | Money 5→4 (pay-per-date is unvalidated) |
| D4, D5 | as v0.1 | unchanged | — |
| **D7 Single curated mixer** (the reviewer's alternative) | — | 3,2,3,4,3,3,5,3 | See §12.3 |
| D6 Friends-first | — | gated out | Not primarily a dating app (ER-01), as in v0.1 |

**Shared factors** (probability; effect):

| Factor | Probability | Effect |
|---|---|---|
| F1 eLitmus refuses the channel or verification | 0.5 | eLitmus leverage falls to 2 for every direction |
| F2 A rival runs singles tables in Bengaluru | 0.5 | Differentiation −1 for event formats (D2, D2-lite, D7) |
| F3 Offline operations harder than planned | 0.5 | Safety −1 and money −1 for offline formats (D2, D2-lite, D3, D7) |
| F4 Build capacity short | 0.4 | Feasibility −1 for every direction except D7 |
| F5 Low willingness to pay | 0.5 | Money −1 for every direction |

**Results.**

| Direction | Total, no shocks | Total, all shocks | Ranked first (share of draws) | D2-lite strictly ahead of it |
|---|---:|---:|---:|---:|
| **D2-lite** | **3.75** | **2.85** | **77.0%** | — |
| D2 (v0.1 scope) | 3.45 | 2.55 | 4.6% | 91.2% |
| D1 | 3.30 | 2.85 | 15.4% | 79.9% |
| D7 | 3.25 | 2.60 | 1.9% | 95.7% |
| D3 | 3.10 | 2.55 | 1.1% | 97.0% |
| D4 | 2.75 | 2.40 | 0.0% | 99.7% |
| D5 | 2.25 | 1.90 | 0.0% | 100% |

The reviewer's two stress vectors for D2 reproduce exactly: 3.25 ("closer competition, no permission, scope risk") and 3.65 ("narrower consent-first MVP"). Raising the chance of eLitmus refusing from 0.2 to 0.8 moves D2-lite's first-place share from 80.1% to 73.4%, and D1's from 12.9% to 18.2%.

**Reading.**

- D2-lite is not chosen by its decimals. It passes the hard gates (a dating product, feasible in the hours, not a clone), and it stays first because its biggest risks are mostly shared with its rivals: eLitmus's permission and willingness to pay.
- Its specific risks (a competitor in Bengaluru, offline operations) cost it about as much as its higher fit and skew scores earn.
- D1 wins about one draw in six, mostly when the event-specific shocks land and judgement noise favours D1. That is why D1 stays the conceptual fallback, and why it is not built in parallel.
- All of these scores remain judgements.

### 12.3 The reviewer's alternative, on its merits

The review suggested "scheduled mutual-consent introductions at a single curated public meetup without elaborate tables, using limited preference filtering". This is D7: one larger hosted mixer (about 20–40 people) followed by the same private picks.

**For D7:**

- It needs the least software: no table allocation.
- Each person meets more people per evening.
- The format is familiar.

**Against D7:**

1. **Differentiation.** Mixers and speed dating with mutual match cards are long established. With D7, the consent-first follow-up becomes the only difference, and a well-known one.
2. **Hesitancy.** Open mingling asks people to approach strangers, which is exactly what hesitant members avoid. The owner raised this concern on 29 Nov. A seated, hosted table with cards is the more supportive structure (PRODUCT_RESEARCH.md finding 12; vendor-grade evidence).
3. **Density and balance.** D7 needs 20–40 people at one place and time, which makes the cold start harder. Its balance is harder to control than seat by seat.
4. **The assignment.** Evaluators judge "a working product" (S-31). With D7, most of the experience happens offline and the software is mostly an RSVP form.
5. **Safety.** A larger, less structured crowd.

D7 scores 3.25 and ranks first in only 1.9% of correlated draws. **It is not adopted.** Revisit it only if a pilot shows that small tables cannot be filled.

### 12.4 Feasibility probes

The full records (command, environment, inputs, expected and actual results, limits, runtime) are in `experiments/gateA/README.md`. These are disposable probes on synthetic data, not product code.

| Probe | Result | Limits that matter |
|---|---|---|
| E0 Source register | Pass. All 52 quoted S and F statements were found verbatim in the captured brief and form. The register needed no correction. Two derivation corrections were made: ER-02 and ER-03 (explain in writing; the in-product parts are IR-06 and IR-08), and ER-11 (no credentials field on the form, so the logins are published synthetic demo logins) | The captures are tool renderings, not byte-exact. The G rows were checked by the reviewer against the pasted text |
| E1 Seating | Pass. All 12 fixtures passed. Against exhaustive search over 400 random pools: 0 invalid tables, 0 double seats, 0 false-empty results, 0 reason disagreements. Over 26 weeks × 10 seeds: no silent drops, and straight men about 4.8 weeks between seats (theory 4.67) | Packing gap of one table in 4.5% of pools. The search limit hit 6% of unseated member-weeks in the simulation. Same-gender seating is rare at pilot density. About 1 table in 10 is cancelled after cancellations. 75% of tables still give everyone two candidates after no-shows |
| E2 Isolation | Pass, 10 of 10 (four runs) after one harness fix to the listen backlog. Run 1 failed T10 with connection resets, and is recorded | One process with a global lock. No CSRF, XSS, rate-limit or session-expiry tests |
| E3 Booking | Pass. The race came out exactly full in 20 of 20 trials. 0 violations over 3,000 random sequences (120,000 operations). Both negative controls failed, as they should: the unsafe variant oversold in 20 of 20; the late-confirm mutant broke invariants in 12 of 300 | Single-node SQLite. No real provider or webhook signature. Thin coverage of late cancellations (14) |
| E4 Hosting | **Not run.** Only the terms were reviewed: Supabase pauses free projects after a week of low activity and keeps the data; Vercel's commercial-use clause could not be re-verified today | Needs a host candidate and the owner's free accounts. It must pass before the architecture is approved |
| E5, E6 | Not applicable: real sign-up and a provider sandbox are out of scope (PD-27, PD-18) | They become blocking only if the owner brings either back |

### 12.5 Capability sizing against capacity

**Capacity.** Assuming 6 hours a day from 30 Nov to 6 Dec gives 42 hours, with 7 Dec as buffer. The owner confirms this under AP-2. Gate A work done on 30 Nov comes out of the same 42 hours.

**Must-list.** Claude's sizing, for a feasibility check (`experiments/gateA/scope_budget.py`). It is not an implementation plan, and not the owner's estimate.

| ID | Capability | Hours |
|---|---|---|
| M1 | Sandbox entry, seeding, clock, reset and delete, persona switcher | 3.0–4.5 |
| M2 | Booking, holds, credit, simulated checkout, cancellations | 4.0–6.0 |
| M3 | Seating, queue, reasons | 2.5–4.0 |
| M4 | Reveal, previews, simulated check-in | 1.5–2.5 |
| M5 | Private picks, results, deletion of one-sided picks | 2.0–3.0 |
| M6 | Matches and minimal messages, unmatch and block | 2.0–3.0 |
| M7 | Report and block, scoped moderator | 1.5–2.5 |
| M8 | Public pages, notices, responsive, basic accessibility | 1.5–2.5 |
| M9 | Automated invariant and authorisation checks | 2.5–3.5 |
| M10 | Deployment, E4, smoke test | 2.0–3.0 |
| M11 | Repository, README, inventory, form answers, journey | 2.0–3.0 |
| M12 | Architecture decisions, revalidation follow-up | 1.5–2.5 |
| **Total** | | **26.0–40.0 (midpoint 33.0)** |

**Arithmetic.**

- At the midpoint, the must-list uses 78.6% of 42 hours, leaving 9 hours (21%) of contingency. That meets the review's 75–80% planning ceiling.
- At the high end, only 2 hours remain. Keeping a 20% buffer at the high end would need 50 hours, or about 7.1 hours a day.

**Cut order** if the burn rate runs ahead of plan:

1. S1, the pair link (0.5–1 h).
2. S2, the sign-up walkthrough (1–1.5 h).
3. S3, the late-payment demonstration (0.5–1 h).
4. C1, structured second-meet proposals instead of free-text messages (saves about 1 h).
5. C2, moderator actions limited to hide only (about 0.5 h).

These never cut booking correctness, isolation, authorisation, report and block, honest labels or deployment reliability.

**If the owner has about 5 hours a day (35 h):** the midpoint leaves 2 hours, so apply the cuts from the start. **Below about 5 hours a day:** reconsider D1 before building, rather than shipping half of D2-lite.

### 12.6 Capacity, no-show and money: corrected numbers

- **Long-side waits** (`experiments/gateA/stress_economics.py`):

  | Women's share | Weekly participation | Weeks between seats |
  |---|---|---|
  | 20% | 50% | 8.0 |
  | 26% | 50% | 5.7 |
  | 30% | 50% | 4.7 |
  | 40% | 50% | 3.0 |
  | 30% | 100% | 2.3 |

  v0.1's "every man seated within three weeks" assumed every woman attends every week. It is withdrawn.
- **No-shows, at 85% independent show-up:**
  - 37.7% of six-person tables are complete.
  - 88.2% of 3:3 tables still give every attendee two candidates. For 2:2 tables the figure is 52.2%, and for 4:4 tables 97.6%.
  - With correlated no-shows (intra-table correlation 0.1 and 0.3), complete tables rise to 46.4% and 58.9%, but the "two candidates each" share falls to 85.0% and 82.5%.
- **Money.**
  - Each paid seat contributes ₹247.41.
  - Break-even is 2, 4 or 5 paid seats at a host cost of ₹300, ₹900 or ₹1,200 per table.
  - Capped by women's seats, the Base scenario falls from 1,125 to 608 tables a month at 30% women: ₹1.05 crore gross a year and ₹65 lakh contribution before fixed costs. The detail is in PRODUCT_THESIS.md §10.

### 12.7 Risk register changes

- R16–R19 are added to §8: a competitor's singles tables in Bengaluru, eLitmus declining, same-gender waits, and table cancellations.
- R5, R10 and R11 are updated: R10 and R11 are retired for the public demo by PD-27 and PD-18.

### 12.8 Validation against the brief after remediation

| Brief requirement | How D2-lite meets it | Status |
|---|---|---|
| A dating product, end to end, not a clone (S-14, S-19, S-24) | Meet first; consent-first follow-up; no feed, swipe or pre-meeting chat; overlap with Timeleft stated | Specified. AC-T9 runs at build time |
| Think about sign-ups, revenue and legal implications (S-15–S-17) | Written go-to-market, business model and legal plan; the paid seat is visible and usable (simulated); the acquisition mechanism is explained in the product | Specified; written answers drafted as talking points |
| A working product at a live URL (S-31, S-35) | M1–M10 | Not built. Feasibility probed (E1–E3); E4 open |
| "Some user ids and passwords" (S-32) | Published synthetic demo logins; a sandbox per login | Specified (E0, E2) |
| A repository with run instructions; code reviewed in person (S-36–S-38) | M11; the owner explains all the code (IR-15) | Specified |
| Original work and the candidate's decisions; disclosure (S-39–S-43) | AP-1–AP-3 are the owner's to make; third-party and AI-use notes | **Pending the owner's approvals** |
| No spending expected (S-44) | Free tools only; no paid services without the owner's approval | Specified. E4 confirms the free tier |

No explicit requirement or constraint is violated by the proposal. Two depend on actions not yet taken: the owner's approvals, and E4.
