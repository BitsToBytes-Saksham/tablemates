# Product research: "Reinvent the Dating App" (eLitmus assignment)

> Evidence gathered before choosing a product direction: who the users are, what hurts, what already exists, what the research says about how matching markets behave, and where the openings are. The recommendation itself is in SOLUTION_EVALUATION.md and PRODUCT_THESIS.md.

| Field | Value |
|---|---|
| Document | PRODUCT_RESEARCH.md |
| Version | 0.2 (Gate A remediation, 30 Nov 2026). v0.1 is preserved at git tag `gateA-reviewed`. Changed: findings 6 and 11, the Timeleft row, new §5.6, §6 qualifications, O-6–O-9, §9, §10 and sources W76–W83 |
| Date | 29 Nov 2026 |
| Owner | Saksham (candidate, acting as founder) |
| Submission deadline | 7 Dec 2026 (owner, 29 Nov 2026). Interview 15 Dec 2026 |
| Inputs | The eLitmus brief (primary source of truth), REQUIREMENTS.md v0.2 (a provisional interpretation), web research on 29 Nov 2026, and two toy-model experiments (SOLUTION_EVALUATION.md §6) |
| AI assistance | Researched and drafted with an AI assistant (Claude). Every figure links to a source below; the owner approves the conclusions (S-40, S-42) |

## How to read the evidence

Every material claim carries a grade, because a vendor's survey and a peer-reviewed paper should not carry the same weight.

| Grade | Meaning | How much weight it can bear |
|---|---|---|
| **A** | Peer-reviewed research, official statistics, regulatory text, a company's own filings, documentation or store listing about its own product | Can carry a design decision |
| **B** | Reputable reporting or analysis of primary data (business press, trade press, research summaries) | Can carry a decision if it agrees with other sources |
| **C** | A survey or claim by a party with a commercial interest in the answer (dating apps, security vendors) | Direction only. Never quoted as a precise population fact |
| **D** | Listings, user reviews, tertiary summaries | Anecdote or price point only |
| **INF** | My inference from graded evidence | Stated as reasoning, not fact |
| **ASM** | An assumption with no evidence yet | Must be tested (see §10) |
| **SIM** | Output of the toy model in `experiments/` | Shows structure under stated assumptions, never predicts outcomes |

Source numbers such as [W12] refer to §11. IDs such as S-11 or ER-05 refer to REQUIREMENTS.md.

## Contents

- [1. Key findings](#1-key-findings)
- [2. Scope, method and limits](#2-scope-method-and-limits)
- [3. The problem behind the brief](#3-the-problem-behind-the-brief)
- [4. Users](#4-users)
- [5. Market and existing solutions](#5-market-and-existing-solutions)
- [6. What research says about matching mechanisms](#6-what-research-says-about-matching-mechanisms)
- [7. Regulatory and trust context](#7-regulatory-and-trust-context)
- [8. Opportunities](#8-opportunities)
- [9. Facts, inferences, assumptions and hypotheses](#9-facts-inferences-assumptions-and-hypotheses)
- [10. Gaps and how to close them](#10-gaps-and-how-to-close-them)
- [11. Sources](#11-sources)

---

## 1. Key findings

1. **The pool is skewed, and the skew is structural.** Women were about 29% of B.Tech and BE enrolment in AISHE 2020-21 and 31% of undergraduate engineering enrolment in AISHE 2023-24 [W1, W2] (B). Dating platforms in India are reported to be about 26% women [W3, W4] (C, dated). An eLitmus 2020–23 cohort is mostly engineering graduates (ASM-04), so a women's share of roughly 25–35% is the planning range (INF). Any mechanism that ignores this repeats the classic failure: women flooded, men invisible.
2. **Indian singles say apps produce talking, not meeting.** In a vendor-sponsored survey of 1,000+ singles in eight cities, two in three dating or matrimony app users had never met a match in person and 70% called endless swiping futile [W9] (C). Three in four women said they felt overwhelmed [W10] (C).
3. **Trust is the binding constraint for women, and fakes are common.** Bumble's India survey reported that 83% of women had faced online harassment, one in three weekly [W5] (C). McAfee's 2026 India release says 60% had received a dating invite later found to be fake and 46% had discovered they were talking to a bot or fake profile [W6] (C).
4. **Intent is mostly serious.** In Match Group's 2026 India survey, 85% of singles said they want a long-term relationship (89% of Gen Z), and 72% said they only date people they see a future with [W12, W13] (C). Loneliness is real: 35% often or always feel lonely [W12] (C).
5. **The incumbents are moving offline, which validates the direction and raises the bar.** In 2026 Tinder launched Events and Group Hangouts, and Bumble launched Plans [W16, W19, W20] (A, B). Tinder's direct revenue fell 2% and payers 4% in Q3 2026, while Hinge grew revenue 19% [W15, W18] (B). Thursday shut its app in favour of ticketed events [W37] (B).
6. **"Dinner with strangers" is an established format, including in Bengaluru, and people pay for it.** Timeleft runs tables of 4–6 in 250+ cities and calls itself "not a dating app" [W28, W29, W30] (A). Bengaluru hosts weekly stranger dinners at around ₹199–499 [W33, W34], themed tables for introverts and newcomers at ₹845–1,199 [W67], and at least one singles-only "table of 6 to 7" from ₹500 [W66] (D). At least one app (Dine O'Clock) already blends dating and friendship at tables of six [W36] (A). **The format is not new, even locally; any claim to novelty must rest on something else.** (Gate A, verified 30 Nov 2026.) Timeleft's current product goes further than v0.1 recorded:

- singles dinners and drinks, with groups balanced by gender and age;
- vetted public venues;
- no one-to-one messages before meeting;
- an event group chat that stays open afterwards;
- connections that can be invited to a next booking;
- phone verification;
- block and report [W76, W77, W79, W80] (A).

Its two official descriptions of follow-up differ. The help centre says everyone at an event is connected automatically [W80]; the how-it-works page says members choose whom to stay connected with [W76]. Either way, a tablemate can be reached afterwards through the group chat. Its Bengaluru page lists only Wednesday dinners at ₹709, with no singles events [W78]. The overlap with D2 is broad (§5.6).
7. **Group dating has failed before.** Grouper (three friends meet three friends) shut down in 2016 [W42] (D), and Tinder discontinued Tinder Social in 2017 amid privacy concerns and confusion about its purpose [W43] (B).
8. **Research says structure beats prediction.** Pair-specific attraction could not be predicted from 100+ pre-meeting measures [W47] (A), and a major review found no compelling evidence that matching algorithms work [W49] (A). Restricting who can initiate in unbalanced markets reduces wasted effort [W45] (A), and scarce interest signals raise acceptance [W46] (A). More options make people more rejecting [W50] (A).
9. **A recruitment company running a dating product has precedent in India.** Info Edge (owner of Naukri) runs Aisle and Jeevansathi; Aisle grew revenue 35% to about ₹13 crore in Q2 FY27 but still made an operating loss [W25] (B).
10. **India monetises poorly on subscriptions.** India gives Hinge 8.5% of its downloads but 0.8% of its revenue [W23] (B), and Aisle cut entry pricing to weekly plans from ₹99 [W26] (B). This matches the form's premise that users do not want to pay (F-08).
11. **A zero-cost build is feasible, with known traps.** Free tiers exist for every component, but Supabase pauses idle projects, its default email sender only reaches team members, Render's free tier sleeps after 15 minutes, Vercel Hobby is non-commercial only (W59, 29 Nov; the clause did not appear in the pages fetched on 30 Nov [W83], so it must be re-checked under E4), Supabase keeps a paused project's data [W82], and free Gemini usage terms rule out sending personal data [W52–W61] (A). Details and the proofs of concept are in SOLUTION_EVALUATION.md §7.
12. **Hesitancy is real, but structure and low-pressure formats reduce it.** Timeleft says its personality quiz shows that many of its users are introverts [W68] (C), and it credits fixed tables, booked venues and clear end times. Indian dating companies report a shift to low-pressure first meetings: 41% of Bengaluru singles prefer a coffee shop to fine dining for a first date (Aisle) [W70], 37% of young singles say they plan group or double dates (Tinder) [W69], and a survey of 10,463 daters names "third place" low-pressure dating as a 2026 trend [W71] (all C). Tinder's India relationship expert says group settings take the pressure off a first date [W72] (C). Timeleft's core users are often people who have just moved to a city, and in Calgary about half of each week's diners are regulars [W73] (B). Writers trying stranger dinners describe real nerves beforehand [W75] (B). **The format will not suit everyone, so it has to be built to lower the barrier.**

---

## 2. Scope, method and limits

**What was done (29 Nov 2026).**
- Re-read the brief and the live form line by line (REQUIREMENTS.md §2 holds the 62 source statements).
- Several dozen targeted web searches: Indian user evidence, incumbents' 2026 results and features, Indian and global alternatives, failed attempts, open-source dating software, peer-reviewed research on matching markets, and the free-tier terms of candidate services.
- Two toy-model experiments: a comparison of five matching mechanisms in a gender-skewed pool, and an arithmetic model of seat capacity and revenue (`experiments/`, results in SOLUTION_EVALUATION.md §6).

**What was not done, and why it matters.**
- **No interviews or surveys of real users.** The owner does not have time for them before the deadline, so every user-need claim here rests on secondary data. The product itself is instrumented to test the hypotheses from the first real sign-up (§10).
- **No eLitmus data.** The gender mix, cities and reachability of the 2020–23 cohort are unknown (Q-04). All cohort numbers are assumptions.
- **Paywalled data was not used** (for example Statista and app-intelligence panels). Where a figure appeared only behind a paywall, it was left out.
- **Vendor surveys dominate the Indian consumer evidence.** Juleo, Bumble, McAfee, Match Group, Aisle and Breeze all sell something related to the answer. Their numbers are used for direction only and never as precise population facts.
- **Legal points for in-person events** (venue liability, state drinking-age rules, event cancellation terms) were identified but not researched in depth. They are listed as open items in §7.

---

## 3. The problem behind the brief

### 3.1 What eLitmus is trying to achieve

Read as a founder brief rather than a coding task, the brief sets out four outcomes (S-03–S-19):

| Outcome | Source | What it implies |
|---|---|---|
| A new revenue line from assets eLitmus already has | S-07–S-10, S-12 | The product must use eLitmus's candidate base or corporate relationships, and must earn even when most users refuse to pay (F-08) |
| Something the 2020–23 cohort will value enough to pay for | S-11, S-12 | The value must be concrete for early-career people who are careful with money (S-05, S-06) |
| A product that is not "another Tinder or Hinge clone" | S-19, S-23, S-24 | The core loop itself has to differ, not just the features |
| Evidence that the candidate can own a product end to end | S-14–S-18, S-26 | Acquisition, revenue, legal and reasoning are judged, not only code |

There is also an unstated constraint: **the dating product must not damage the hiring brand** (S-03, S-04). Corporate customers trust eLitmus with candidates' data, so dating data must never touch hiring (IR-19) and any outreach to the candidate base must be consent-based (IR-20).

### 3.2 Explicit, inferred, discretionary and ambiguous

REQUIREMENTS.md already classifies every statement. The summary below is what matters for choosing a direction.

| Class | Examples | Where recorded |
|---|---|---|
| **Explicit** (the brief says so) | Own a dating app end to end, covering sign-ups, revenue and legal (ER-01–ER-04); no Tinder or Hinge clone (ER-05); a working product at a live URL with logins (ER-09–ER-11); web or PWA (ER-17); zero spend expected (ER-18); original work with disclosure (ER-15, ER-16) | REQUIREMENTS §4 |
| **Inferred** (follows from the brief) | One evaluator can try the two-sided loop alone (IR-01); time-based mechanics can be shown in one sitting (IR-04); monetisation is visible in the product (IR-06); the plan works when most never pay (IR-07); dating and hiring data are kept apart (IR-19); gender imbalance is addressed (IR-28) | REQUIREMENTS §5 |
| **Discretionary** (the brief makes it the candidate's call, S-25, S-40) | The problem, segment and core mechanic; relationship intent; brand; verification method; monetisation model; stack; whether to use AI | Decided in SOLUTION_EVALUATION.md §10 |
| **Genuinely ambiguous** | Where credentials go, given the form has no field (AMB-02); how different is different enough (AMB-04); what "over a million users" means (AMB-12); whether eLitmus's brand and data may be used (Q-03, Q-04) | REQUIREMENTS §14, §20 |
| **Resolved since v0.1** | The submission deadline: 7 Dec 2026, confirmed by the owner (was AMB-01, ASM-01, Q-01) | REQUIREMENTS v0.2 |

### 3.3 Degrees of freedom

| Dimension | Fixed by the brief | Free to choose | Evidence that should drive the choice |
|---|---|---|---|
| Problem | It must be a dating app (S-13, S-14) | Which dating problem | Findings 1–4 |
| Segment | Start from the 2020–23 cohort (S-11) | Which sub-segment and city | Finding 1, ASM-03, ASM-04 |
| Core mechanic | Not a Tinder or Hinge clone (S-19) | Everything else | Findings 5–8 |
| Relationship intent | None | Casual, serious or friendship-first | Finding 4; the 2026 Dating Bill (REQUIREMENTS §0.4) |
| Monetisation | Must earn revenue (S-16) despite reluctant payers (F-08) | Model, price and payer | Findings 6, 9, 10 |
| Platform | Web app or PWA (S-30) | Stack, hosting, tools (S-28) | Finding 11 |
| Use of eLitmus assets | Corporate relationships and candidate base exist (S-09) | How, if eLitmus agrees | IR-19, IR-20, Q-03, Q-04 |
| AI | Allowed for code (S-29) | Whether the product uses AI | Finding 8 and the free-tier terms [W61] |

---

## 4. Users

### 4.1 The population

The brief gives a size (over a million users from the 2020–23 batches, S-11) and a profile (high-potential candidates outside the top colleges, price-sensitive when they took the test, S-05, S-06). The rest is inference.

| Attribute | Evidence | Grade | Planning value |
|---|---|---|---|
| Age | 2020–23 graduating batches imply about 24–29 in late 2026 | INF (ASM-04) | 23–30 |
| Field | eLitmus serves engineering and IT hiring | INF (ASM-04) | Mostly engineering and IT |
| Share of women | B.Tech 28.7% and BE 28.5% female in AISHE 2020-21 [W1]; engineering UG 31.1% female in 2023-24 [W2] | B | 25–35%, base case 30% |
| Share of women on Indian dating apps | About 26% in Woo's 2018 survey of 20,000 urban Indians [W3], repeated by Redseer [W4] | C, dated | Expect around a quarter unless the design changes it |
| City | IT hubs such as Bengaluru, Hyderabad, Pune, Chennai and NCR | ASM-03 | Launch in one city |
| Life stage | Early career; many have moved cities for work | INF | Loneliness and a thin local network are likely (finding 4) |

### 4.2 Segments and what each needs

| Segment | Job to be done | What they fear | What they need from the product |
|---|---|---|---|
| **Women in the cohort** (short side) | Meet someone serious without wading through noise | Harassment, fakes, being judged on photos, unsafe first meetings | Verified people, control over contact, a safe setting, low effort |
| **Men in the cohort** (long side) | Actually get to meet someone | Invisibility, endless swiping with no replies, paying for nothing | A fair chance to be seen, outcomes rather than boosts |
| **LGBTQ+ members** | Meet people without outing themselves | Exposure to colleagues or family | Discretion, and tables or introductions that fit their orientation |
| **People new to a city** (overlaps the above) | Build a social life as well as date | Loneliness, awkwardness | Low-pressure group settings and a friendship path |
| **eLitmus** (the business customer) | New revenue without brand damage | Being seen as a dating company by employers; misuse of candidate data | A separate brand and data wall, consent-based outreach, measurable revenue |
| **Venues** (if the mechanic is offline) | Fill weekday tables | No-shows, bad behaviour | Reliable bookings and a host or contact |
| **Evaluators** | Judge the product in minutes | Empty demos, broken logins | A self-contained demo loop (IR-01, IR-02) |

### 4.3 Pain points and the evidence for them

| # | Pain point | Evidence | Grade | Who feels it |
|---|---|---|---|---|
| P1 | Matching rarely turns into meeting | Two in three app users never met a match in person [W9] | C | Both |
| P2 | Swiping feels futile and tiring | 70% call endless swiping futile [W9]; at least 48% report psychological or emotional fatigue [W11] | C | Both |
| P3 | Women are overwhelmed | Three in four women feel overwhelmed [W10]; trade press describes "match overload" for women and "swipe fatigue" for men in India [W14] | C, B | Women |
| P4 | Harassment online | 83% of women report online harassment, one in three weekly; 59% feel unsafe [W5] (general online, not dating-only) | C | Women |
| P5 | Fakes and scams | 60% received a fake dating invite; 46% found they were talking to a bot or fake profile; 33% were catfished [W6]; 75% saw AI-looking fake profiles [W7]; in 2024, 39% said a potential love interest turned out to be a scammer [W8]; 78% of women in the Juleo survey saw fake profiles [W11] | C | Both, women more |
| P6 | Men are invisible in a skewed market | Women are about a quarter of app users [W3, W4]; attention concentrates on the most desirable profiles [W48, W51] | C, A | Men |
| P7 | Intent mismatch | 85% want long-term relationships [W12]; trade press cites mismatched intentions as a core complaint [W14] | C, B | Both |
| P8 | Loneliness, especially after moving | 35% often or always lonely; 58% feel connected online but lonely in real life [W12, W13] | C | Both |
| P9 | Paying feels like paying for nothing | Subscription monetisation in India is very low [W23]; Aisle cut entry pricing to ₹99 a week [W26]; the form itself says users do not want to pay (F-08) | B | Both, men more |
| P10 | Meeting strangers is intimidating | Writers describe nerves before stranger dinners [W75]; Timeleft markets its structure to introverts [W68]; Indian singles favour low-pressure first meetings [W69, W70, W71] | B, C | Both, introverts most |

### 4.4 How people meet today, and where it breaks

| Route | How it works | Where it breaks for this cohort | Grade |
|---|---|---|---|
| Swipe apps (Tinder, Bumble) | Photos, then swipes, then chat, then maybe a date | P1–P6, P9 | INF from §4.3 |
| Intent apps (Hinge, Aisle) | Richer profiles, prompts, curated picks, verification | Better on intent and trust, still profile-first with the same skew [W21, W26] | B |
| Matrimony sites and family | Biodata, family-led, marriage-first | Too early and too formal for many 24–29-year-olds who want to date first (INF); out of scope unless the thesis needs it (OOS-14) | INF |
| Friends and colleagues | Introductions within a network | Thin networks after moving; dating colleagues is risky (INF) | INF |
| Offline events (stranger dinners, speed dating, run clubs) | Pay for a ticket and meet a group | Mostly friendship-framed and, as far as the listings show, unverified; gender balance depends on the organiser (§5.3) | D, INF |

### 4.5 Unmet needs (synthesis)

1. **Meet in person quickly, without a long chat-screening phase** (P1, P2), in a setting that feels safe for women (P4, P5).
2. **Know the other people are real and serious** before giving time or contact details (P5, P7).
3. **A fair shot for the long side** that does not mean flooding the short side (P3, P6).
4. **Pay for outcomes, not visibility**, at an early-career price (P9).
5. **A social path as well as a romantic one**, because many in this cohort are new to their city (P8).

---

## 5. Market and existing solutions

### 5.1 State of the market in late 2026

| Fact | Source | Grade |
|---|---|---|
| Match Group Q3 2026 revenue $891M, down 3%. Tinder direct revenue $480M, down 2%. Hinge revenue $220.6M, up 19%, with 23% more payers | [W15] | B |
| Tinder payers fell 4% year on year in Q3 2026; Hinge earns about $30 per payer, roughly double Tinder | [W18] | B |
| Match Group total payers 13.8M, down 727,000 year on year | [W17] | B |
| Match Group's Q3 release credits early results from Events and Group Hangouts | [W16] | A |
| Tinder launched Group Hangouts (groups of friends match with other groups around activities) in September 2026; Bumble launched Plans for casual group meet-ups | [W19] | B |
| Tinder piloted an in-app Events feature in Los Angeles in March 2026; Bumble is adding events | [W20] | B |
| Thursday, a London dating app, shut its app citing "rapidly declining consumer interest" after 2M lifetime users, and now sells event tickets | [W37] | B |

**Reading (INF).** Growth has moved from volume-swiping (Tinder) to intent and outcomes (Hinge) and, in 2026, to in-person formats. That validates an offline-first direction. It also means an incumbent could copy any format quickly, so a defensible advantage has to come from something incumbents lack: here, a verified cohort and a trusted distribution channel (§8).

### 5.2 India specifics

| Fact | Source | Grade |
|---|---|---|
| Hinge relaunched in India on 30 Sep 2026 with a phased waitlist, Face Check verification, Screenshot Protection and a contact Block List; commentators question who the waitlist decides is worth dating | [W21, W24] | A (company release), B |
| India is Hinge's second-largest market by downloads and registrations and third by monthly active users | [W22] | B |
| India accounts for 8.5% of Hinge downloads but 0.8% of its revenue | [W23] | B |
| Aisle (Info Edge) Q2 FY27 revenue about ₹13 crore, up 35.1%, billings up 40%, operating loss ₹3 crore | [W25] | B |
| Aisle introduced weekly premium plans from ₹99 in July 2025 | [W26] | B |
| Aisle ran a limited-period offer of free premium features for verified women | [W27] | C |

**Reading (INF).** India is a large, under-monetised market where the leading "serious" app is still loss-making after a decade, and where the newest incumbent move (Hinge's waitlist and verification) targets exactly the trust problem. Competing on features inside the app is a losing game for a newcomer. Competing on how and where people meet is not.

### 5.3 Solution landscape

| Product | Approach | Strengths | Limitations relevant here | Grade |
|---|---|---|---|---|
| Tinder | Swipe on photos; 2026 additions Events, Group Hangouts, Double Date [W19, W20, W43] | Scale, brand | Payer decline [W18]; skew and fatigue (§4.3) | B |
| Hinge | Prompts, curated "Most Compatible", verification; India waitlist [W21] | Intent, trust features | Profile-first; low India monetisation [W23] | A, B |
| Bumble | Women message first; 2026 Plans [W19] | Women's control over first contact | Still profile-first, so the skew and the overload move rather than disappear (INF) | B, INF |
| Aisle | Serious-intent Indian app; "Invites"; weekly plans [W26] | Indian context, intent | Loss-making [W25]; still profile-first | B |
| Timeleft | Personality-matched tables of 4–6 at a restaurant; venue revealed the day of; 3M+ users, 250+ cities [W28, W29, W31]. Verified 30 Nov 2026 (Gate A): singles dinners and drinks balanced by gender and age, with singles coffee "still a small test" [W77]; no one-to-one messages before meeting; an event group chat that stays open afterwards; connections invited to a next booking; phone verification; block and report [W76, W79, W80]. Post-event connections are automatic per its help centre [W80] but chosen per its how-it-works page [W76] (v0.1's "mutual Connect chat" is withdrawn) | Proven demand for stranger tables; simple loop; continuity already exists | Calls itself not a dating app [W30]; meal paid separately [W31]; Bengaluru lists only Wednesday dinners at ₹709, with no singles events [W78]; no-shows reported [W32] | A, B |
| Dine O'Clock | Tables of six; "part dating app, part social friend-finder" [W36] | The closest concept to a dating-at-a-table product | Small (18 App Store ratings at the time of checking); no India evidence | A |
| Small World and similar, Bengaluru | Weekly "Dinner with Strangers" at ₹499 in Koramangala (a 2025 listing) [W33]; "Lunch with Strangers" from ₹199 (2026) [W34] | Local proof that people pay for stranger meals | Unverified attendees; friendship framing; no matching | D |
| StepOut | Stranger dinners and city events in six Indian cities, from ₹699 [W35] | India presence, balanced-crowd positioning | Describes itself as not a dating app | D |
| Dinner With Singles (Bengaluru) | A singles-only "table of 6 to 7" at an Indiranagar bar, from ₹500, with no host or games [W66] | Local proof that a dating-intent table sells | An event listing; no verification, matching or follow-up shown | D |
| HighTable and Two Tables (Bengaluru) | Themed stranger tables, including an "Introverts Table" (₹845) and "New to Bangalore" (from ₹1,199) [W67]; Two Tables aims for a fair gender ratio and uses conversation cards [W74] | Organisers already design for introverts and newcomers | Friendship-framed; no post-event mechanics shown | D, B |
| Thursday Events | Ticketed singles events in 75+ cities after shutting the app [W37, W38] | Dating intent, in person | Large mixers, not curated tables; no verification evidence | B, D |
| Breeze | No chat: daily selection, then an instant date at a partner bar for €9 including a first drink; pay upfront; ghosters frozen [W39]; 752,000 dates [W40] | Pays per date, aligned incentives | One-to-one dates with strangers met online; mixed reviews, venue problems [W40, W41] | A, B, D |
| Grouper (closed 2016) | Three friends meet three friends for drinks [W42] | Group safety | Needed users to recruit friends; shut down [W42] | A, D |
| Tinder Social (closed 2017) | Groups of friends plan meet-ups [W43] | Group format | Privacy concerns, unclear purpose [W43] | B |
| Noii | Wound down video speed dating to focus on live meet-ups [W64] | — | Evidence against video-first | B |
| Duolicious, Alovoa, pH7Builder | Open-source dating software [W44, W65] | Code to learn from | AGPLv3 (Duolicious) obliges releasing derivative server code; reusing a dating codebase also strains the originality rule (S-43) | A, D |

### 5.4 What the failures teach

- **Grouper and Tinder Social:** asking people to organise their own friends adds friction and privacy risk (INF from [W42, W43]). A table of strangers, curated by the platform, avoids both, which is what Timeleft does at scale [W29].
- **Thursday:** the app layer lost interest while the events kept going [W37] (B). The software has to serve the meeting, not compete with it for attention.
- **Breeze's reviews:** reliance on partner venues creates complaints about distance and changed venues [W40, W41] (B, D). Venue choice and communication must be designed carefully.
- **Timeleft no-shows:** a table where most people did not turn up was reported [W32] (B). Commitment devices (prepayment, penalties) matter.

### 5.5 Open-source implementations

Open-source dating apps exist: Duolicious (Python and TypeScript, AGPLv3, quiz-based matching) [W44], Alovoa (Java) and the pH7Builder dating CMS (PHP) [W65]. None implements table formation or post-meeting picks. **Decision:** study them only for ideas; reuse no dating codebase. AGPL obligations and the brief's originality rule (S-39, S-43) both point the same way. General-purpose libraries are fine if disclosed (S-41, S-42).


### 5.6 Closest competitor, feature by feature (Gate A, 30 Nov 2026)

This replaces v0.1's narrower picture of Timeleft (finding F02 of the Gate A review). Official product pages describe features, not how well they work. Behaviour may vary by city and version, so it must be re-checked before submission.

| Capability | Timeleft (evidence) | Tablemates (proposal) | Judgement |
|---|---|---|---|
| Meet first, no feed, a small table | Yes [W29, W76] | Yes | Not unique |
| Singles-only, balanced tables | Singles dinners and drinks balanced by gender and age; coffee is a test [W77] | Reciprocal candidates for everyone; balance preferred | Not unique. Balance at booking is not balance at attendance |
| Prompts, inviting people to a later table | Impressions; invite connections to a next booking [W76, W79] | Cards. Second meetings arranged through messages after a match | Not unique |
| Verification | Phone verification at sign-up [W76] | Cohort verification, if eLitmus agrees (simulated in the demo) | A possible channel-specific difference. It proves cohort membership, not identity or safety |
| Contact before meeting | No one-to-one messages; an event group chat opens 30 minutes before [W76] | No messages at all before meeting | A small difference |
| Contact after meeting | Automatic connections [W80] or chosen connections [W76]; the event group chat stays open; messaging any connection [W76] | **No contact of any kind unless both privately picked each other. One-sided interest is never shown** | **A meaningful, testable difference** (AC-T4, AC-T9) |
| Safety | Block or report; never placed together again; automated message checks [W76, W77] | Block or report; never seated together; severity-based interim restriction; review and appeal | Similar |
| Seat allocation | Not described in the sources checked | A wait-ordered queue with stated reasons; no paid or referral priority | A possible difference. We cannot claim Timeleft lacks it without evidence |
| Bengaluru | Wednesday dinners at ₹709; no singles events listed [W78] | Pilot, conditional | A local window today, easily closed (risk R16) |

**Conclusion.** The category exists. The defensible differences are consent-first follow-up, explained allocation and, if eLitmus agrees, the cohort. None is a moat.

---

## 6. What research says about matching mechanisms

| Finding | Source | Grade | Implication for design |
|---|---|---|---|
| Platforms can cut wasted search by restricting what people can do; in unbalanced markets the short side should initiate and the long side should not. This is a theoretical result under model assumptions; it does not guarantee fairness from balanced tables | Kanoria & Saban 2021 [W45] | A | Do not give the long side an unlimited "like" button. Control who can initiate, or replace initiation with a mutual mechanism |
| A scarce, free signal of special interest ("virtual roses") substantially raised acceptance and increased total dates in a field experiment. The signals were sent before dates, so post-table picks are an analogy | Lee & Niederle 2015 [W46] | A | Limit strong signals (for example at most 2 romantic picks per table) so they mean something |
| Machine learning on 100+ pre-meeting measures predicted who is generally desirable (4–27% of variance) but not who desires whom specifically | Joel, Eastwick & Finkel 2017 [W47] | A | Do not sell "compatibility". Get people into the same room and let them judge chemistry |
| A review found no compelling evidence that any matching algorithm works and called profiles a poor substitute for meeting face to face | Finkel et al. 2012 [W49] | A | Same as above; use an algorithm for constraints and fairness, not for prediction claims |
| Online attention follows a steep desirability hierarchy; people message partners about 25% more desirable than themselves; the most-contacted user received 1,504 messages in a month | Bruch & Newman 2018 [W48, W51] | A, B | Open feeds concentrate attention. Allocate exposure, do not auction it |
| More options make people progressively more rejecting; for women it also reduced matches | Pronk & Denissen 2020 [W50] | A | Show few people, in depth, rather than many in passing |
| Greedy pairing on a symmetric score gives a stable matching for those preferences, and 1M users can be paired in about 8 s on 2 vCPUs | Toy benchmark, `experiments/matching_sim.py` | SIM | (Gate A: this is sampled one-to-one pairing over a truncated candidate graph, not constrained table allocation, and not a production figure. Constrained seating was probed separately in E1 (SOLUTION_EVALUATION.md §12.4); it is correct, but needs smarter search at scale) |

**Synthesis (INF).** The evidence favours mechanisms that (1) limit and allocate exposure instead of auctioning it, (2) make interest signals scarce and mutual, and (3) move evaluation to an in-person meeting as early as safety allows, because chemistry cannot be predicted from profiles. These three points become the evaluation criteria in SOLUTION_EVALUATION.md §2.

---

## 7. Regulatory and trust context

REQUIREMENTS.md §8 covers data protection (DPDP Act and Rules, with most duties from 13 May 2027; SPDI Rules meanwhile), the IT Rules as amended in February 2026, CERT-In reporting, consumer-protection and dark-pattern rules, RBI e-mandate rules and the 2026 Dating Bill. That analysis stands. Research for this stage adds three points.

| Point | Status | Consequence |
|---|---|---|
| The 2026 Dating Bill would prohibit casual dating services; it is not law | Verified in REQUIREMENTS research (source 17 there) | Framing the product around serious intent may lower exposure if the Bill advances (INF). It is not a safe harbour: the Bill is a pending private member's Bill as introduced, so watch its progress before any launch (Gate A) |
| Free Gemini API usage: Google may use submitted content to improve its products, human reviewers may read it, and the terms say not to submit personal information [W61] | A (archived 2025 terms; the 2026 terms were not re-read in full) | No free-tier LLM may process member data. AI in the product would need a paid tier or none |
| In-person events add obligations: venue safety, state minimum drinking ages that differ from the age gate, cancellation and refund terms, and the handling of in-person misconduct reports | **Not researched in depth (open)** | Keep alcohol out of anything the platform sells; show cancellation and refund terms before payment (LR-10, FR-MON-04); add a requirement for in-person conduct reports (REQUIREMENTS_REVISIONS.md RV-17, RV-18) |

---

## 8. Opportunities

| ID | Opportunity | Evidence | Strength |
|---|---|---|---|
| O-1 | **Meet first, judge chemistry in person.** Replace the online pre-screening loop with an early, safe, in-person meeting | P1, P2; [W47, W49]; incumbents moving offline [W16, W19, W20] | Strong |
| O-2 | **Verified cohort as the trust layer.** eLitmus can confirm that a member is a real candidate from the 2020–23 batches without sharing any scores | P5; Hinge now competes on verification [W21]; eLitmus already holds candidate accounts (S-09) | Strong, but depends on eLitmus agreeing (Q-03) |
| O-3 | **Allocate exposure fairly in a skewed pool.** Balanced seating or short-side initiation instead of an open feed | Finding 1; [W45, W48]; SIM results (SOLUTION_EVALUATION.md §6) | Strong |
| O-4 | **Scarce, private, mutual signals after meeting.** Interest is revealed only when it is mutual | [W46, W50] | Moderate (lab and field evidence, not from India) |
| O-5 | **Pay per outcome, not per feature.** Charge for a seat or a date, never for visibility | P9; Breeze's model [W39]; Bengaluru ticket prices [W33, W34] | Moderate (willingness to pay in this cohort is untested, ASM) |
| O-6 | **Intent clarity.** Serious dating by default (Gate A: the friendship path is deferred in the MVP) | Finding 4; friendship-framed competitors [W30, W35] | Moderate |
| O-7 | **Continuity beyond a one-off evening.** Turn a good table into a second meeting | Thursday's app lost interest [W37]. (Gate A: v0.1's "Timeleft's tables reset each week" is withdrawn. Timeleft lets members invite connections to their next booking [W76, W79]) | Weak: not a differentiator |
| O-8 | **Use eLitmus's corporate relationships for B2B** (for example "new in the city" tables sponsored by employers for new joiners) | S-09 only | Withdrawn for dating (Gate A, F13): employer sponsorship could reveal who takes part. Only a separate, later friends initiative could use it |
| O-9 | **Low pressure by design.** In the MVP, one short hosted café table with a fixed end time, tablemates known in advance and conversation cards. (Gate A: the coffee-for-four format and booking with a friend are deferred) | P10; [W68, W69, W70, W71] | Moderate (vendor evidence) |

---

## 9. Facts, inferences, assumptions and hypotheses

| Statement | Type | Basis |
|---|---|---|
| The brief targets the 2020–23 cohort of over a million users | Fact | S-11 |
| Women are about 29–31% of engineering enrolment | Fact (B) | [W1, W2] |
| Women will be about 30% of the cohort's sign-ups | Assumption | ASM-05; no eLitmus data (Q-04) |
| Most Indian singles want long-term relationships | Vendor claim (C) | [W12] |
| Pre-meeting traits did not predict pair-specific attraction in one large speed-dating dataset. This does not show that chemistry is unpredictable everywhere, or that every recommender fails (Gate A) | Fact (A), bounded | [W47] |
| Incumbents are investing in in-person formats in 2026 | Fact (A, B) | [W16, W19, W20] |
| Stranger-table dining is a paid, scaled format, and Timeleft already runs singles tables in some cities | Fact (A) | [W29, W77] |
| A verified, balanced table makes women more willing to join than an app does | Hypothesis | H3 in PRODUCT_THESIS.md |
| Members will pay about ₹299 per seat after a free first table | Hypothesis | H4. Local listings are asking prices, not completed purchases or repeat demand [W33, W34, W35] |
| eLitmus can and will let the product verify cohort membership | Assumption | Q-03; not known |
| Venues in Bengaluru will host tables on weeknights without a fee | Assumption | No evidence gathered |
| Group dating can work where Grouper failed, because the platform curates strangers instead of asking users to bring friends | Inference | [W42, W43] versus [W29] |
| Hesitant or introverted members will book a first table if the format is structured and low-pressure | Hypothesis | H7 in PRODUCT_THESIS.md; [W68] |

---

## 10. Gaps and how to close them

| Gap | Why it matters | Cheapest way to close it | When |
|---|---|---|---|
| No first-hand user evidence | Every pain point above is secondary | Interviews are not possible before submission (owner's time). Instead: the desk evidence in this document, and a product that logs every step of the funnel so H1–H7 are measured from the first real sign-up | From launch |
| Cohort gender mix, cities and reachability | Drives density and the long-side waitlist | Ask eLitmus (Q-04); meanwhile plan on 30% women and test 26% and 40% (SOLUTION_EVALUATION.md §6) | Open question |
| Willingness to pay | Drives the revenue answer (F-08) | Local prices are known [W33, W34, W66, W67]; in a pilot, measure paid conversion after the free table (H4) | Pilot |
| Venue willingness | The model depends on free or cheap weeknight hosting | Two conversations with Koramangala venues; ask what they would want per cover | Pilot |
| Safety in practice | The thesis claims group tables feel safer | In a pilot, measure report accessibility and response times and repeat incidents, split by gender. Report counts are not a target, because fewer reports can mean worse reporting (Gate A, F11) | Pilot |
| Does a real table produce mutual picks? | The core hypothesis H1 | The pilot, using the app's picks data | Pilot |
| In-person legal obligations | Venue, alcohol and refund rules | A short legal review before any real launch | Before launch |

---

## 11. Sources

Accessed 29 Nov 2026 unless stated. Grades as defined at the top.

**Brief**
- [B1] eLitmus, "Reinvent the Dating App" brief and submission form. Links in REQUIREMENTS.md §23 (A).

**Users and problem**
- [W1] Careers360 (PTI), "Highest enrolment in BA courses, maximum PhD students in engineering and tech streams: AISHE report", 30 Jan 2023 (AISHE 2020-21: B.Tech 28.7%, BE 28.5% female): https://news.careers360.com/aishe-report-2022-highest-enrolment-in-ba-courses-maximum-phd-students-in-engineering-and-tech-stream (B)
- [W2] Education for All in India, "STEM Enrolment and Gender in Indian Higher Education" (AISHE 2023-24: Engineering & Technology UG 31.1% female): https://educationforallinindia.com/stem-enrolment-and-gender-in-indian-higher-education-one-headline-number-two-very-different-stories/ (B)
- [W3] Business Insider India, "India's dating apps have way more men than women, says study", 7 Dec 2018 (Woo survey, 26% women): https://www.businessinsider.in/indias-dating-apps-have-way-more-men-than-women-says-study/amp_articleshow/66984671.cms (C)
- [W4] Redseer, "Who's winning in India's dating and matrimony market": https://redseer.com/articles/whos-winning-in-indias-dating-matrimony-market-and-where-are-the-opportunities-for-platforms-and-investors/ (B/C)
- [W5] Bumble, "Bumble India Safety Guide" (survey: 83% of women harassed online): https://bumble.com/IndiaSafety (C)
- [W6] McAfee India press release, 10 Feb 2026: https://www.mcafee.com/en-in/consumer-corporate/newsroom/press-releases/2026/20260210.html (C)
- [W7] IT Voice, "60% of Indians have received an invite to a dating app or site later found to be fake" (75% saw AI-looking fakes): https://www.itvoice.in/60-of-indians-have-received-an-invite-to-a-dating-app-or-site-later-found-to-be-fake (C)
- [W8] McAfee India press release, 12 Feb 2024 ("Modern Love"): https://www.mcafee.com/en-in/consumer-corporate/newsroom/press-releases/2024/20240212.html (C)
- [W9] Indian Television, "Juleo-YouGov report: Two in three users never meet matches in person", Sep 2024: https://indiantelevision.com/mam/juleo-yougov-report-two-in-three-users-never-meet-matches-in-person/ (C)
- [W10] ThePrint (ANI/VMPL release), Juleo-YouGov Indian Matchmaking 2024 Report: https://theprint.in/ani-press-releases/2-out-of-3-users-of-dating-matrimony-apps-have-never-had-an-in-person-meeting-reveals-the-juleo-yougov-indian-matchmaking-2024-report/2253945 (C)
- [W11] SheThePeople, "78% Of Women On Matchmaking Apps Encounter Fake Profiles": https://shethepeople.tv/news/fake-profiles-matchmaking-apps-survey-matrimony-app-scams-6950352 (C)
- [W12] Indian Television, "In a world of endless swipes, 35 per cent of Indian singles still feel lonely" (Match Group–Ipsos, 2026): https://indiantelevision.com/mam/in-a-world-of-endless-swipes-35-per-cent-of-indian-singles-still-feel-lonely/ (C)
- [W13] MediaNews4U, Match Group–Ipsos survey, 22 Sep 2026: https://www.medianews4u.com/35-of-indian-singles-feel-lonely-while-70-actively-build-new-social-connections-match-group-ipsos-survey/ (C)
- [W14] Global Dating Insights, "Swipe Fatigue Pushes Indian Singles Toward Offline Dating Events": https://www.globaldatinginsights.com/featured/swipe-fatigue-pushes-indian-singles-toward-offline-dating-events/ (B)

**Market and competitors**
- [W15] Global Dating Insights, "Match Group Q3 2026 Results": https://www.globaldatinginsights.com/featured/match-group-q3-2026-results-hinge-growth-and-new-plans-for-tinder/ (B)
- [W16] Match Group, "Match Group Announces Third Quarter Results" (PR Newswire via Finviz), 2 Nov 2026: https://finviz.com/news/413561/match-group-announces-third-quarter-results (A)
- [W17] Barchart via Webull, "Match Group's Q3 2026 earnings results": https://www.webull.com/news/15856414522711040 (B)
- [W18] Webull, "Match (MTCH) Q3 2026 Earnings Call Transcript" summary: https://www.webull.com/news/15858144823239680 (B)
- [W19] TechCrunch, "Tinder adapts to a social, IRL dating future with 'Group Hangouts' feature", 30 Sep 2026: https://techcrunch.com/2026/09/30/tinder-adapts-to-a-social-irl-dating-future-with-group-hangouts-feature/ (B)
- [W20] Fortune, "Dating apps are trying to cure swiping fatigue with pickleball, trivia nights, and fewer chats", 20 Sep 2026: https://fortune.com/2026/09/20/dating-apps-tinder-bumble-breeze-irl-events-gen-z-swipe-fatigue/ (B)
- [W21] Outlook Business (Hinge press release), "Made For Love: Hinge Introduces A More Intentional Way To Find Love In India": https://www.outlookbusiness.com/spotlight/pr-wire/made-for-love-hinge-introduces-a-more-intentional-way-to-find-love-in-india (A)
- [W22] Global Dating Insights, "India Becomes Hinge's Second-Largest Market": https://www.globaldatinginsights.com/from-the-web/hinge-india-second-largest-market/ (B)
- [W23] Sensor Tower, "Hinge dating app performance 2026": https://sensortower.com/blog/hinge-dating-app-performance-2026 (B)
- [W24] ThePrint, "Hinge is trying to change how Indians date", 11 Oct 2026: https://theprint.in/opinion/the-dating-story/hinge-india-dating-apps-safety-features/3068467/ (B)
- [W25] YourStory, "Info Edge reports steady business growth ahead of leadership transition", Oct 2026: https://yourstory.com/2026/10/info-edge-steady-business-growth-leadership-transition (B)
- [W26] Global Dating Insights, "Aisle Network Marks 11th Anniversary With Changes To Premium Model": https://www.globaldatinginsights.com/featured/aisle-network-marks-11th-anniversary-with-changes-to-premium-model/ (B)
- [W27] Deccan Chronicle, "Aisle Dating App Removes Barriers for Women with Free Access to their Premium Features": https://www.deccanchronicle.com/lifestyle/aisle-dating-app-removes-barriers-for-women-with-free-access-to-their-premium-features-1891656 (C)
- [W28] Apple App Store, "Timeleft: Make New Friends IRL" (US listing): https://apps.apple.com/us/app/-/id6466442949 (A)
- [W29] Apple App Store, Timeleft listings (formats, Connect, scale): https://apps.apple.com/gb/app/app/id6466442949 and https://apps.apple.com/app/id6466442949 (A)
- [W30] Timeleft Help Centre, "Is Timeleft a Dating App?": https://help.timeleft.com/hc/en-150/articles/14235939426716-Is-Timeleft-a-Dating-App (A)
- [W31] Timeleft website (group assignment and pricing FAQ): https://timeleft.com/vn/home-page/ and https://timeleft.com/sea/ (A)
- [W32] Axios Washington DC, "There's a new app pairing people up for weekly dinner dates", Aug 2024: https://www.axios.com/local/washington-dc/2024/08/18/timeleft-app-dinner-friends-dc (B)
- [W33] Explocity Bangalore, "Dinner With Strangers" at Small World, Koramangala, ₹499: https://bangalore.explocity.com/events-in-bangalore/dinner-with-strangers (D)
- [W34] District, "Lunch with Strangers – Bengaluru", from ₹199: https://www.district.in/events/lunch-with-strangers-bengaluru-jun13-2026-buy-tickets (D)
- [W35] Urbanaut, "Dinner with strangers by StepOut (Hyderabad)", from ₹699: https://urbanaut.app/spot/dinner-with-strangers-by-stepout-hyd (D)
- [W36] Apple App Store, "Dine O'Clock: match & meet & eat": https://apps.apple.com/us/app/id6753163879 (A)
- [W37] Global Dating Insights, "Thursday Shutters Dating App to Shift Focus on Real-World Events": https://www.globaldatinginsights.com/featured/thursday-shutters-dating-app-to-shift-focus-on-real-world-events/ (B)
- [W38] Bradford Today, "Singles ditching apps for in-person dating events", Jan 2025 (Thursday in 75+ cities): https://bradfordtoday.ca/local-news/thursday-dating-toronto-apps-in-person-events-10138103 (D)
- [W39] Apple App Store, "Breeze – Offline Dating App" and "Breeze – No Chat, Just Dates": https://apps.apple.com/uz/app/id1478108023 and https://apps.apple.com/us/app/id1478108023 (A)
- [W40] Global Dating Insights, "Breeze Sees Growing But Gradual Success After London Expansion": https://www.globaldatinginsights.com/featured/breeze-sees-growing-but-gradual-success-after-london-expansion/ (B)
- [W41] Trustpilot, Breeze reviews (2.0 of 5, 152 reviews): https://au.trustpilot.com/review/breeze.social (D)
- [W42] Y Combinator, "Grouper": https://www.ycombinator.com/companies/grouper (A); Wikipedia, "Grouper social club" (shut down October 2016): https://en.wikipedia.org/wiki/Grouper_social_club (D)
- [W43] AOL, "Tinder bets on group dating feature to win back Gen Z" (Tinder Social discontinued in 2017): https://www.aol.com/news/tinder-bets-group-dating-feature-215742343.html (B)
- [W44] Wikipedia, "Duolicious" (AGPLv3; Python, TypeScript): https://en.wikipedia.org/wiki/Duolicious (D)
- [W64] Global Dating Insights, "Noii Shuts Down Video Dating App to Focus on Live Meetups": https://www.globaldatinginsights.com/from-the-web/noii-shuts-down-video-dating-app-to-focus-on-live-meetups/ (B)
- [W65] Ecosyste.ms, repositories tagged "dating-app" (Alovoa, pH7Builder, Duolicious backend): https://repos.ecosyste.ms/topics/dating-app (D)
- [W66] District, "Dinner With Singles Bengaluru Edition" (12 Jun 2025; a table of 6 to 7 singles in Indiranagar, from ₹500): https://www.district.in/dinner-with-singles-bangalore-edition-12th-june-jun12-2025/event (D)
- [W67] Urbanaut, HighTable "Introverts Table" (₹845) and "New to Bangalore" (from ₹1,199): https://urbanaut.app/spot/introverts-table-hightable and https://urbanaut.app/spot/new-to-bangalore-hightable (D)

**Hesitancy and low-pressure formats** (added on 29 Nov after the owner's question about introverted users)
- [W68] Timeleft blog, "What we got wrong about connection" (many users are introverts, by its quiz) and "Timeleft for introverts", 10 Sep 2026: https://timeleft.com/blog/what-we-got-wrong-about-connection/ and https://timeleft.com/blog/timeleft-for-introverts/ (C)
- [W69] NewsBytes, "Tinder's 2026 dating trends show clarity is the new chemistry" (37% of young singles plan group or double dates): https://www.newsbytesapp.com/news/science/tinder-s-2026-dating-trends-show-clarity-is-the-new-chemistry/story (C)
- [W70] Deccan Herald, "Bengaluru dating trends 2026" (Aisle: 41% of Bengaluru singles prefer coffee shops for first dates, 22% fine dining): https://deccanherald.com/india/karnataka/bengaluru/bengaluru-dating-trends-2026-what-women-want-in-love-and-relationships-4019768 (C)
- [W71] Global Dating Insights, "India Trends Towards Low-Pressure Dating In Third Spaces" (QuackQuack survey of 10,463 daters aged 20–35): https://www.globaldatinginsights.com/featured/india-trends-towards-low-pressure-dating-in-third-spaces/ (C)
- [W72] Free Press Journal, "Mumbaikars Turn To Double Dates During Ganeshotsav, Tinder Data Reveals" (Tinder's expert: group settings take pressure off a first date): https://www.freepressjournal.in/amp/mumbai/mumbaikars-turn-to-double-dates-during-ganeshotsav-tinder-data-reveals (C)
- [W73] CBC, "Dinner with strangers? That's how these Calgary residents hope to make friends" (about half of weekly Timeleft users are regulars; core users are often new to the city): https://www.cbc.ca/1.7391333 (B)
- [W74] The News Minute, "How Bengaluru's Two Tables is helping people older than 30 find new friends": https://www.thenewsminute.com/karnataka/how-bengalurus-two-tables-is-helping-people-older-than-30-find-new-friends (B)
- [W75] The Week, "How Timeleft app fosters real-life connections", Sep 2025 (a writer's nerves before dining with five strangers): https://www.theweek.in/magazine/theweek/leisure/2025/09/13/timeleft-app-experience-irl-social-networking-dinner.amp.html (B)

**Research on matching**
- [W45] Kanoria, Y. & Saban, D. (2021). Facilitating the Search for Partners on Matching Platforms. *Management Science* 67(10), 5990–6029: https://doi.org/10.1287/mnsc.2020.3794 (A)
- [W46] Lee, S. & Niederle, M. (2015). Propose with a rose? Signaling in internet dating markets. *Experimental Economics* 18, 731–755: https://doi.org/10.1007/s10683-014-9425-9 (working paper: https://www.nber.org/papers/w17340) (A)
- [W47] Joel, S., Eastwick, P. W. & Finkel, E. J. (2017). Is Romantic Desire Predictable? Machine Learning Applied to Initial Romantic Attraction. *Psychological Science* 28(10): https://doi.org/10.1177/0956797617714580 (A)
- [W48] Bruch, E. E. & Newman, M. E. J. (2018). Aspirational pursuit of mates in online dating markets. *Science Advances* 4(8), eaap9815: https://doi.org/10.1126/sciadv.aap9815 (A)
- [W49] Finkel, E. J. et al. (2012). Online Dating: A Critical Analysis From the Perspective of Psychological Science. *Psychological Science in the Public Interest* 13(1), 3–66: https://doi.org/10.1177/1529100612436522; APS release: https://www.psychologicalscience.org/news/releases/grading-the-online-dating-industry.html (A)
- [W50] Pronk, T. M. & Denissen, J. J. A. (2020). A Rejection Mind-Set: Choice Overload in Online Dating. *Social Psychological and Personality Science* 11(3), 388–396: https://doi.org/10.1177/1948550619866189 (A)
- [W51] MIT Technology Review, "How to date someone out of your league", 30 Aug 2018: https://www.technologyreview.com/2018/08/30/140543/how-to-date-someone-out-of-your-league/ (B)

**Technical feasibility** (used in SOLUTION_EVALUATION.md §7)
- [W52] Supabase pricing: https://supabase.com/pricing (A)
- [W53] Supabase docs, "Project Pausing": https://supabase.com/docs/guides/platform/free-project-pausing (A)
- [W54] Supabase docs, "Send emails with custom SMTP": https://supabase.com/docs/guides/auth/auth-smtp (A); Brevo docs, "Connect Brevo SMTP to Supabase" (default sender capped at 2 messages an hour): https://developers.brevo.com/docs/supabase-smtp-integration (B)
- [W55] Supabase docs, "Production Checklist" (custom-SMTP default of 30 new users an hour): https://supabase.com/docs/guides/deployment/going-into-prod (A)
- [W56] Render docs, "Deploy for Free": https://render.com/docs/free (A); Render, "Platforms with a real free tier for developers in 2026" (14-day grace for expired databases): https://render.com/articles/platforms-with-a-real-free-tier-for-developers-in-2026 (A)
- [W57] Render Community, staff reply on keep-alive pings: https://community.render.com/t/does-my-application-web-service-get-rate-limited/22445 (B)
- [W58] Neon, "Neon vs Supabase Free Tier" (updated 6 Nov 2026): https://neon.com/guides/neon-vs-supabase-free-plan (A for Neon's own limits; C for claims about Supabase)
- [W59] Vercel docs, "Fair Use Guidelines" (Hobby is non-commercial personal use only): https://vercel.com/docs/limits/fair-use-guidelines (A)
- [W60] Razorpay docs, "Quickstart" and "Test and Live Modes": https://razorpay.com/docs/payments/quickstart and https://razorpay.com/docs/payments/dashboard/test-live-modes (A)
- [W61] Google, "Gemini API Additional Terms of Service" (archived version of 7 Oct 2025): https://ai.google.dev/gemini-api/terms-archive/terms_10_07_25; current terms (effective 23 Mar 2026): https://ai.google.dev/terms (A)
- [W62] Resend pricing (free plan 3,000 emails a month, 100 a day; checked earlier on 29 Nov 2026): https://resend.com/pricing (A)
- [W63] CloudZero, "Supabase pricing" (free-tier realtime limit of 200 concurrent connections): https://www.cloudzero.com/blog/supabase-pricing/ (B)
- [W76] Timeleft, "How it works" (connections chosen after the evening; event group chat open 30 minutes before and afterwards; invite connections to a next booking; phone verification; block and report; automated message checks), fetched 30 Nov 2026: https://timeleft.com/how-it-works/ (A)
- [W77] Timeleft, "Singles" (singles dinners and drinks balanced by gender and age; vetted public venues; no one-to-one messages before meeting; reported people never placed together again; membership or a one-time ticket; singles coffee "still a small test"), fetched 30 Nov 2026: https://timeleft.com/singles/ (A)
- [W78] Timeleft, Bangalore page (Wednesday dinners at ₹709; no singles events listed; "not a dating app"), fetched 30 Nov 2026: https://timeleft.com/bangalore/ (A)
- [W79] Timeleft Help Centre, "How do I invite a guest?" (up to five connections; a +1 link; seating together not guaranteed), fetched 30 Nov 2026: https://help.timeleft.com/hc/en-150/articles/27957183804828-How-Do-I-Invite-a-Guest (A)
- [W80] Timeleft Help Centre, "How do I add or remove a connection?" ("Everyone from your event is connected automatically once it ends"; blocking removes the connection), fetched 30 Nov 2026: https://help.timeleft.com/hc/en-150/articles/28540389917852-How-do-I-add-or-remove-a-connection (A)
- [W81] MeitY, FAQs on the February 2026 amendment to the IT Rules (7 days for general grievances; 36 hours for specified Rule 3(1)(b) grievances; 3 hours after a court or government order; 2 hours for Rule 3(2)(b) complaints about exposure of private areas, nudity, sexual acts or impersonation, including morphed images), fetched 30 Nov 2026: https://www.meity.gov.in/static/uploads/2026/02/49d4c4b42fc2d3dce00e0fdcf7ed1389.pdf (A)
- [W82] Supabase knowledge base, "Free project pausing" (paused after too little database activity over a week; a paused project keeps all its data and settings; the restore window and keep-alive traffic are not addressed), fetched 30 Nov 2026: https://supabase.com/kb/faqs/platform/free-project-pausing (A)
- [W83] Vercel docs, "Hobby plan" and "Fair Use Guidelines" as fetched on 30 Nov 2026. Their extracted text did not include the commercial-use clause recorded as W59 on 29 Nov: https://vercel.com/docs/plans/hobby (A)
