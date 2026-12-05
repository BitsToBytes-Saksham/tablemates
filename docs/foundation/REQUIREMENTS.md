# Requirements: "Reinvent the Dating App" (eLitmus assignment)

> This is the requirements baseline for building, submitting and defending the assignment. It does not commit to a technology stack or a product concept, on purpose.

| Field | Value |
|---|---|
| Document | REQUIREMENTS.md, the requirements baseline |
| Version | 0.3, Gate A remediation draft for review |
| Date | 29 Nov 2026 (v0.1, v0.2); 30 Nov 2026 (v0.3) |
| Status | Draft. Items marked ⚠️ need your approval before building starts (§19). v0.3 applies only corrections that come from the sources or the law, not product choices. These cover probe E0 (ER-02, ER-03, ER-11, CON-02, CON-12, AMB-02, Q-02 and the §2 provenance), the legal statement in FR-SAF-03, the data inventory's applicability (§10.1), and scope classes for every requirement (§0.6, Appendix G). Product-direction changes from the Gate A review are proposed in REQUIREMENTS_REVISIONS.md §4 (RV-31–RV-46). They await approvals AP-1–AP-3, and none is approved by silence |
| Owner | Saksham (candidate, acting as founder) |
| Submission deadline | 7 Dec 2026, confirmed by the owner on 29 Nov 2026 (the brief and the form give none) |
| Sources analysed | The eLitmus brief "Reinvent the Dating App", the generic instructions, and the live Google Form (10 fields). On 30 Nov 2026 the Doc was re-read through the Drive connector and the form through WebFetch; both are captured in `sources/`. Every quoted S and F statement was found verbatim (probe E0) |
| AI assistance | Drafted with an AI assistant (Claude). The owner makes and approves the decisions (S-40, S-42) |
| Deliberately not covered | Technology stack and product concept (§1.3) |

**Short on time?** Read §0 first, then §19 (the decisions you need to make), then §4 and §5.

## Contents

- [0. At a glance](#0-at-a-glance)
- [1. About this document](#1-about-this-document)
- [2. Source register](#2-source-register)
- [3. Problem framing and context](#3-problem-framing-and-context)
- [4. Explicit requirements](#4-explicit-requirements)
- [5. Implicit requirements](#5-implicit-requirements)
- [6. Functional requirements](#6-functional-requirements)
- [7. Non-functional requirements](#7-non-functional-requirements)
- [8. Legal and regulatory requirements](#8-legal-and-regulatory-requirements)
- [9. Security requirements and threat model](#9-security-requirements-and-threat-model)
- [10. Data requirements](#10-data-requirements)
- [11. Architecturally significant requirements and open design decisions](#11-architecturally-significant-requirements-and-open-design-decisions)
- [12. Constraints and granted freedoms](#12-constraints-and-granted-freedoms)
- [13. Assumptions](#13-assumptions)
- [14. Ambiguities and interpretations](#14-ambiguities-and-interpretations)
- [15. Edge cases](#15-edge-cases)
- [16. Failure scenarios](#16-failure-scenarios)
- [17. Acceptance criteria and definition of done](#17-acceptance-criteria-and-definition-of-done)
- [18. Out of scope](#18-out-of-scope)
- [19. Decisions requiring human approval](#19-decisions-requiring-human-approval)
- [20. Open questions for eLitmus](#20-open-questions-for-elitmus)
- [21. Traceability matrix](#21-traceability-matrix)
- [22. Glossary](#22-glossary)
- [23. References](#23-references)
- [Appendix A: Product thesis template](#appendix-a-product-thesis-template)
- [Appendix B: Decision record template](#appendix-b-decision-record-template)
- [Appendix C: Journey log template](#appendix-c-journey-log-template)
- [Appendix D: Dark-pattern checklist for dating monetisation](#appendix-d-dark-pattern-checklist-for-dating-monetisation)
- [Appendix E: Proposed demo personas](#appendix-e-proposed-demo-personas)

---

## 0. At a glance

**What this is.** A requirements baseline derived line by line from the eLitmus brief, the generic instructions and the live submission form. It names no technology and picks no product idea. The brief says you must "independently develop the product idea" and "make the key decisions" (S-40), so §6 states what any concept must satisfy and §19 lists the decisions only you can make.

### 0.1 Non-negotiables

1. **A working product at a live URL.** It must be a working product, not a design or prototype. Submit the full link, not a shortened one, and evaluators must be able to "experience your product" (ER-09, ER-10).
2. **Logins for evaluators.** The brief promises a place for user IDs and passwords, but the live form has no such field and warns against submitting passwords (ER-11, AMB-02).
3. **Complete source code on GitHub, with run instructions.** The code is examined in person (ER-12, ER-13, ER-20).
4. **Not a Tinder or Hinge clone.** The experience must be genuinely different, reached by studying the market and challenging how things are usually done (ER-05–ER-07).
5. **End-to-end ownership.** Cover how people sign up, how the app earns money and what its legal implications are (ER-02–ER-04).
6. **Visible reasoning.** Evaluators want to know why you chose things, not only what you built (ER-08).
7. **Originality and disclosure.** The work must be your own, and you must disclose any templates, open source and third-party components (ER-15, ER-16).
8. **All 10 required form fields,** including your eLitmus Candidate ID (ER-14, IR-26).
9. **A web app or PWA** (ER-17).
10. **Live and explainable through the 15 Dec interview** (ER-20).

### 0.2 Decide before you build

| Decision | ID | Why now |
|---|---|---|
| Product thesis: the problem, the segment and the core mechanic | HD-01 | The differentiating features, growth plan and monetisation all depend on it |
| What kind of relationships it is for (casual, serious or friendship-first) | HD-02 | Shapes the features and the regulatory exposure (§8.1) |
| Brand: standalone or eLitmus | HD-03 | Needed for the landing page and legal pages |
| How users prove they are real | HD-04 | Trust and safety with no budget |
| Which sensitive attributes to collect | HD-05 | Privacy and fairness |
| Monetisation model | HD-07 | Needed for form question 8 and the paywall |
| How evaluators get logins | HD-11 | The form has no field for them |
| Your own submission date | HD-18 | The deadline is 7 Dec 2026 (owner), so pick a target that leaves a buffer |

### 0.3 Top risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| Tight deadline | Submission closes on 7 Dec 2026 (owner, 29 Nov 2026), 8 days from today; the interview follows on 15 Dec | CON-03, HD-18 |
| Slow first impression | Many free hosts sleep when idle, so the first load can take tens of seconds | NFR-AVL-03, FS-01 |
| Empty or broken demo | Dating needs two sides, and several evaluators will share the same accounts | IR-01, IR-03, FR-DEM-05 |
| Skewed user pool | The eLitmus user base probably has far more men than women, which is the classic way dating apps fail | ASM-05, IR-28 |
| "Different" turns out not to be different | In October 2026 Hinge added a vetted waitlist, screenshot blocking and profile verification in India | AMB-04, AC-12 |
| Data and brand | Promoting a dating app to a database of job seekers needs fresh consent and a hard wall between dating data and recruiters | IR-19, IR-20, LR-13 |
| Legal deadlines | The IT Rules, as amended in February 2026, give 2 hours to act on complaints about intimate images | FR-SAF-03 |

### 0.4 Legal snapshot as of 29 Nov 2026 (not legal advice; check before relying on it)

- **Data protection (DPDP Act).** Most obligations start on **13 May 2027**. A proposal to bring them forward to November 2026 had still not been notified as of 23 Nov 2026, according to compliance trackers. Until then, the older SPDI Rules under the IT Act still apply.
- **IT Rules.** Amendments in force since **20 Feb 2026** set these limits: 3 hours to act on court or government orders, 2 hours for complaints about intimate images, and 7 days to resolve grievances. They also require labels on AI-generated content and reminders to users every 3 months.
- **Dark patterns.** The consumer regulator's 2023 guidelines list 13 dark patterns. They apply to paywalls, trials and cancellations.
- **Dating Bill.** A Bill introduced in Parliament in February 2026 would prohibit casual dating services. It is still under deliberation and is not law.

### 0.5 Requirement counts

<!-- AUTO:COUNTS:START -->
| Set | MUST | MUST\* (conditional) | SHOULD | SHOULD\* (conditional) | COULD | Total |
|---|---|---|---|---|---|---|
| Explicit (§4) | 19 | 0 | 1 | 0 | 0 | 20 |
| Implicit (§5) | 22 | 1 | 7 | 0 | 0 | 30 |
| Functional (§6) | 52 | 8 | 21 | 2 | 13 | 96 |
| Non-functional (§7) | 18 | 0 | 21 | 0 | 2 | 41 |
| Legal (§8) | 14 | 0 | 5 | 0 | 0 | 19 |
| Security (§9) | 13 | 1 | 5 | 0 | 0 | 19 |
| Data (§10) | 7 | 0 | 2 | 0 | 0 | 9 |
| **All requirements** | **145** | **10** | **62** | **2** | **15** | **234** |

| Other registers | Count |
|---|---|
| Architecturally significant requirements | 12 |
| Open design decisions | 12 |
| Constraints | 14 |
| Freedoms | 6 |
| Assumptions | 17 |
| Ambiguities | 18 |
| Edge cases | 41 |
| Failure scenarios | 20 |
| Acceptance scenarios | 18 |
| Out of scope | 14 |
| Decisions for you | 21 |
| Questions for eLitmus | 10 |
<!-- AUTO:COUNTS:END -->

---

### 0.6 Scope classes for the submission (v0.3, Gate A)

Every requirement now has a scope class and an applicability in the D2-lite submission (Appendix G; generated by `tools/scope_classes.py`). Priorities are unchanged unless REQUIREMENTS_REVISIONS.md proposes a change.

| Class | Meaning | Requirements |
|---|---|---|
| A | An assignment deliverable: explicit in the brief or form, or needed to answer it | 39 |
| B | A demo invariant: needed for the public synthetic demo to be correct, safe and honest | 101 (plus 11 proposed) |
| C | An optional refinement; cut first | 40 (plus 4 proposed) |
| D | A real-launch obligation or hypothesis. Applies to a real service with real members; out of the submission unless marked "Adapted" | 54 (plus 2 proposed) |

Of the 156 MUST or MUST\* rows in v0.2, 129 are in the submission as built or adapted. The other 27 are not applicable to D2-lite, or are launch obligations, each with its reason in Appendix G. This separation does not use "demo" to dodge duties that real visitors' data would create: the public demo collects no real personal data (§10.1).

---

## 1. About this document

### 1.1 Purpose

- Turn the brief into requirements that can be checked, before any design or build work starts.
- Give every requirement a source, so nothing is invented and nothing is lost (§21).
- Separate what is mandatory from what is only recommended, and point out every assumption that needs your approval.

### 1.2 Scope

The document covers two horizons.

- **Demo:** the deployment you submit for evaluation. Most MUST requirements apply here.
- **Launch:** a hypothetical real launch by eLitmus. It is used in the legal section and in your form answers on go-to-market, scaling and monetisation. It is not built.

### 1.3 Deliberately left open

- **Technology stack.** §11.2 lists the design decisions and what drives each one, but gives no answers.
- **Product concept.** The brief makes this your call (S-25, S-40). §6 holds requirements that apply to any concept. The FR-DIFF placeholders get filled in once you approve a thesis (Appendix A).

### 1.4 Conventions

| Prefix | Meaning |
|---|---|
| S-, G-, F- | Source statements from the brief, the generic instructions and the form (§2) |
| ER-, IR- | Explicit and implicit stakeholder requirements (§4, §5) |
| FR-, NFR- | Functional and non-functional system requirements (§6, §7) |
| LR-, SEC-, DR- | Legal, security and data requirements (§8–§10) |
| ASR-, DD- | Architecturally significant requirements and open design decisions (§11) |
| CON-, FRE- | Constraints and granted freedoms (§12) |
| ASM-, AMB- | Assumptions and ambiguities (§13, §14) |
| EC-, FS- | Edge cases and failure scenarios (§15, §16) |
| AC- | Acceptance scenarios (§17) |
| OOS-, HD-, Q- | Out of scope, decisions needing your approval, questions for eLitmus (§18–§20) |

**Priority (the Pri column)**

- **MUST** is mandatory. The source states it, the law requires it for this kind of product, or a mandatory deliverable cannot work without it.
- **SHOULD** is strongly recommended. Skipping it needs a written reason in the decision log.
- **COULD** is optional and adds quality if there is time.
- **WON'T** is out of scope for this submission (§18).
- **MUST\*** or **SHOULD\*** applies only if its stated condition holds, such as "if the product uses location".

**Verify column (§4, §5):** D = live demo, R = repository, W = written material (README, docs, form answers), F = the form, I = the interview.

**Trace column:** this names the source statements and the parent requirement. FR, NFR, LR, SEC and DR rows are system-level requirements that elaborate the ER and IR rows.

**⚠️** marks an assumption or decision that needs your approval. Every numeric target in this document is a proposal until you approve it under HD-21.

---

## 2. Source register

**Provenance (v0.3, Gate A probe E0).** The brief was re-read on 30 Nov 2026 from the linked Google Doc ("Reinvent the Dating App"; fileId 1NNrEoA8R3t0GFGP0p3FPJhFGOLMzHSDYCYI6gsYlc-o; last modified 15 Nov 2026) through the Google Drive connector. The live form was re-read the same day with WebFetch. Both captures are in `sources/brief_2026-11-30.md` and `sources/form_2026-11-30.md`. `experiments/gateA/e0_register_check.py` found all 52 quoted strings in the S and F rows verbatim, after normalising quote marks and Markdown. The twelve paraphrased rows were checked by hand. The G rows quote the generic instructions that the owner pasted into the conversation; the Gate A reviewer had that text directly. Both captures are tool renderings, not byte-exact exports. (v0.2 said: "The brief was read from the linked Google Doc, titled 'Reinvent the Dating App', and it matches the attached text. The form was checked live on 29 Nov 2026." That claim now rests on a stored capture.)

| ID | Where | Statement | Kind |
|---|---|---|---|
| S-01 | Brief heading | **Founder framing**: "Start up founder of a Dating App" | Framing |
| S-02 | Doc title | **Reinvent**: "Reinvent the Dating App" | Framing |
| S-03 | §1 | **Hiring mission**: "eLitmus is committed to ensuring its corporate customers get talent which can do justice." | Context |
| S-04 | §1 bullets | **Quality-focused customers**: quality talent is hard to find, most companies chase quantity, and the few that care use eLitmus (for example, Flipkart as a two-room start-up). | Context |
| S-05 | §1 | **Candidate base**: eLitmus serves "candidates with potential but not studying in a top college", who write the pH Test "to gain access to quality jobs". | Context |
| S-06 | §1 | **Affordability**: the test is priced "much lower than say CAT or GATE or JEE" so that "no deserving candidate loses out due to lack of finances". | Context (values) |
| S-07 | §1 | **Cost pressure**: "And this is when we have to offer many more services." | Context |
| S-08 | §1 | **Monetise assets**: "Coming up with innovative solutions to monetize what we have" | Goal |
| S-09 | §1 | **Assets**: "We have corporate relationships, a large candidate database" | Context |
| S-10 | §2 | **Alternate services**: revenue can come from "offering alternate services". | Goal |
| S-11 | §2 | **Population**: "over a million users from 2020 to 2023 batches" | Context |
| S-12 | §2 | **Willingness to pay**: "Can we offer them services which they may be open to paying for ?" | Goal |
| S-13 | §2 | **Dating app idea**: "One of them we could think of is a dating app." | Context |
| S-14 | §2 | **Core mandate**: "your one line statement is to end-to-end own and develop a dating app." | Directive |
| S-15 | §2 | **Sign-ups**: end-to-end ownership means thinking about "getting users to sign up" | Directive |
| S-16 | §2 | **Revenue**: end-to-end ownership also means "earning revenue" | Directive |
| S-17 | §2 | **Legal**: it also covers "any other legal implications". | Directive |
| S-18 | §2 | **Own success**: "not looking for someone who can just write code of an application but own its success too." | Evaluation |
| S-19 | §2 | **No clone**: "just do not make another Tinder or Hinge clone." | Prohibition |
| S-20 | §2 | **Product builder**: "We want you to approach this as a product builder." | Directive |
| S-21 | §2 | **Landscape**: "Observe the existing landscape" | Directive |
| S-22 | §2 | **Opportunities**: "identify opportunities" | Directive |
| S-23 | §2 | **Challenge conventions**: "challenge conventional approaches" | Directive |
| S-24 | §2 | **Different experience**: "build something that offers a genuinely different experience." | Directive |
| S-25 | §2 | **Open direction**: "There is no predefined solution." The direction, the problem and the product "are entirely up to you." | Permission |
| S-26 | §2 | **Reasoning**: "We are interested in the reasoning behind your decisions, not just the features you implement." | Evaluation |
| S-27 | §2 | **No checklist**: "There is no fixed feature checklist." | Permission |
| S-28 | §3 | **Any stack**: free choice of "technology stack, programming language, framework, database, platform or development tools", and "There are no restrictions on your technical approach." | Permission |
| S-29 | §3 | **AI for code**: "You are completely free to use any AI for generating code." | Permission |
| S-30 | §3 | **Form factor**: "You may build a web application, progressive web application or a combination of these." | Constraint |
| S-31 | §3 | **Working product**: "your submission must demonstrate a working product rather than just a design or prototype." | Directive |
| S-32 | §3 | **Evaluator logins**: the form will take "the url with some user ids and passwords so that we can play around with the app." | Directive |
| S-33 | §3 | **Form questions**: "The submission form will also have questions associated with the app." | Directive |
| S-34 | §4 | **Submit via form**: submit the URLs "along with the answers to questions in the google form". | Directive |
| S-35 | §4 #1 | **Live app**: "A link/ url to live, accessible application that allows the evaluation team to experience your product." | Deliverable |
| S-36 | §4 #2 | **Repository**: "A link to GitHub repository containing the complete source code." | Deliverable |
| S-37 | §4 #2 | **Run instructions**: "Include the necessary instructions to run the application." | Deliverable |
| S-38 | §4 #2 | **Code reviewed in person**: the source code "will be evaluated only in the in person discussions." | Evaluation |
| S-39 | §5.1 | **Original work**: "The assignment must represent your own original work." | Rule |
| S-40 | §5.1 | **Own decisions**: "You are expected to independently develop the product idea, make the key decisions and take ownership of the implementation." | Rule |
| S-41 | §5.1 | **Public resources**: "You may use publicly available resources, documentation, libraries and development tools." | Permission |
| S-42 | §5.1 | **Disclosure**: templates, open-source projects and third-party components are acceptable "but their use must be disclosed." | Rule |
| S-43 | §5.1 | **No copying**: "Submitting an existing product, copied project or another person's work as your own is strictly prohibited." | Rule |
| S-44 | §5.2 | **Zero spend**: "You are not expected to spend money", and free tools, services and hosting are "perfectly acceptable." | Constraint |
| S-45 | §6 | **Form link**: fill in the linked Google Form with the submission details. | Directive |
| G-01 | Generic instructions | **Link location**: the submission link is at the bottom of the assignment document. | Process |
| G-02 | Generic instructions | **Read carefully**: "Read the document carefully to understand the problem statement." | Process |
| G-03 | Generic instructions | **Beyond code**: "This isn't just a coding exercise. Think through all the different aspects that go around it." | Evaluation |
| G-04 | Generic instructions | **Rigour**: "Assignments will be evaluated rigorously." | Evaluation |
| G-05 | Generic instructions | **Interview date**: highly rated candidates will be called for an interview on 15 Dec, with details shared separately. | Timeline |
| G-06 | Generic instructions | **Assignment-driven interview**: "If called, the interview will be heavily driven by the assignment." | Evaluation |
| F-01 | Form Q1 | **Respondent email**: the email address recorded with the response. | Form |
| F-02 | Form Q2 | **Candidate ID**: your eLitmus Candidate Id, the 7-digit ID shown at the top right of your eLitmus account. | Form |
| F-03 | Form Q3 | **Registered email**: the email you registered with on the eLitmus platform. | Form |
| F-04 | Form Q4 | **Name**: full name. | Form |
| F-05 | Form Q5 | **Hosting link**: "Project Hosting link (Heroku, Netlify etc.)", with the note "Provide the complete link. Do not shorten the link." | Form |
| F-06 | Form Q6 | **Repo link**: "Project Github repository link", complete and not shortened. | Form |
| F-07 | Form Q7 | **GTM and scaling**: how you will take the product to market, acquire users, grow adoption and evolve the product over time. | Form |
| F-08 | Form Q8 | **Monetisation**: "Users do not want to pay" and stick to the free part. How will you generate revenue, and which part of the app will you monetise? | Form |
| F-09 | Form Q9 | **Hypothesis and assumptions**: key features and USPs, the target segment, and why you will succeed against established apps. | Form |
| F-10 | Form Q10 | **Journey**: a brief day-by-day account of building the application. The example runs from market research to deployment and smoke testing. | Form |
| F-11 | Form (observed) | **No credentials field**: the form has no field for demo user IDs or passwords, warns never to submit passwords through Google Forms, and shows no deadline. | Observation |

---

## 3. Problem framing and context

### 3.1 Business context

eLitmus runs a low-priced hiring assessment for high-potential candidates from outside the top colleges. It earns from corporate customers that care about hiring quality (S-03–S-07). Keeping the test cheap creates pressure to make money from what eLitmus already has: its corporate relationships and its large candidate base (S-08, S-09). A dating app for the more than one million users from the 2020–23 batches is one possible "alternate service" (S-10–S-13).

### 3.2 The ask, restated

> As the founder, find a real problem in how this population dates. Build a working product that solves it in a different way from Tinder and Hinge. Show how it gets users, earns money and stays legal, and explain why you chose each path (S-14–S-26).

The submission will most likely be judged on five things (derived from the sources):

1. **Product judgement:** the problem, the segment, the differentiation and the reasoning behind them (S-18–S-26, F-09).
2. **Execution:** a working, live product that is easy to use (S-31, S-35).
3. **Ownership:** acquisition, monetisation, legal and operations (S-15–S-17, F-07, F-08).
4. **Engineering and integrity:** code quality, whether it runs, originality and disclosure, all examined in person (S-36–S-43, G-06).
5. **Self-awareness:** an honest journey log and clearly stated assumptions (F-09, F-10).

### 3.3 Stakeholders

| Stakeholder | Interest | What they need |
|---|---|---|
| eLitmus leadership (sponsor) | New revenue without hurting the hiring brand | A credible business case and low brand risk (S-08, S-10) |
| Evaluation team | To assess quickly and fairly | A live app that shows its value within minutes, working logins and clear answers (S-32, S-35, G-04) |
| Interview panel | To probe the reasoning and the code | Decisions that can be explained, readable code and a decision log (S-26, S-38, G-06) |
| Members (end users) | To meet compatible people safely and affordably | Safety, privacy and fair value (S-05, S-06, S-11) |
| Members who never pay (the majority, per F-08) | Value without paying | A free tier that is actually useful |
| eLitmus corporate customers (indirect) | To trust that eLitmus is still a hiring partner | Dating data kept strictly apart from hiring data (S-03, S-09) |
| Moderators and operations | To handle reports within the legal deadlines | Tools and response-time targets (S-17) |
| Regulators: MeitY, Data Protection Board, CCPA, CERT-In, and RBI through payment partners | Compliance | The requirements in §8 (S-17) |
| You, the candidate | To show founder-level ownership with no budget and little time | A tightly scoped plan (S-18, S-44, G-05) |

### 3.4 System context (no technology implied)

```mermaid
flowchart LR
  member[Member on phone or desktop browser] --> app((Dating product as web app or PWA))
  evaluator[Evaluator using demo accounts] --> app
  moderator[Moderator or admin] --> app
  app --> payments[Payment gateway in sandbox mode]
  app --> email[Email delivery]
  app --> media[Media storage]
  app -.-> ai[AI service if adopted]
  elitmus[eLitmus candidate base] -. consented launch channel .-> app
  app ---|no data flow| hiring[eLitmus hiring systems and corporate customers]
```

### 3.5 Target population: what is given and what is assumed

| Attribute | Given in source | Assumed (needs checking) | Ref |
|---|---|---|---|
| Size | More than 1M users (S-11) | How many can actually be reached is unknown | AMB-12 |
| Cohort | 2020–2023 batches (S-11) | These are graduation years, so ages are roughly 24–29 in late 2026 | ASM-04 |
| Background | High-potential, not from top colleges (S-05) | Mostly engineering or IT graduates, early in their careers, many placed in jobs through eLitmus | ASM-04 |
| Finances | Price-sensitive when they took the test (S-06) | Earning now, but still careful with money | ASM-04 |
| Geography | Not stated | India, concentrated in IT hubs such as Bengaluru, Hyderabad, Pune, Chennai and NCR | ASM-03, ASM-04 |
| Gender mix | Not stated | Probably far more men than women. This is critical | ASM-05 |
| Relationship to eLitmus | Test-takers and job seekers (S-05) | They have not consented to dating-related contact | IR-20 |

---

## 4. Explicit requirements

These are stated directly in the sources. Permissions such as "any stack" are listed separately as freedoms in §12.2.

| ID | Requirement | Source | Pri | Verify |
|---|---|---|---|---|
| ER-01 | Own and build a dating app end to end, acting as its founder. | S-01, S-13, S-14 | MUST | D, W, I |
| ER-02 | Explain how people will come to sign up (acquisition), in the written answer to F-07. The product shows the acquisition mechanism, but that part is derived (IR-08). (v0.3 E0 correction. The brief asks for "thinking about getting users to sign up" (S-15). v0.2 read: "Show how people will come to sign up (acquisition), both in the product and in writing.") | S-15, F-07 | MUST | W (D through IR-08) |
| ER-03 | Explain how the product will earn revenue for eLitmus, in the written answer to F-08. The monetised part is visible and usable in the product, a derived requirement from F-08's wording (IR-06). (v0.3 E0 correction. v0.2 read: "Show how the product will earn revenue for eLitmus.", verified D, W.) | S-07, S-08, S-10, S-12, S-16, F-08 | MUST | W (D through IR-06) |
| ER-04 | Identify the product's legal implications and address them. | S-17 | MUST | D, W |
| ER-05 | Do not build another Tinder or Hinge clone. Reinvent the experience. | S-02, S-19 | MUST | D, W |
| ER-06 | Work as a product builder: study the existing market, find opportunities and challenge conventional approaches. | S-20, S-21, S-22, S-23 | MUST | W, I |
| ER-07 | Deliver a genuinely different experience. | S-24 | MUST | D |
| ER-08 | Make the reasoning behind decisions visible, not just the features. | S-18, S-26 | MUST | W, I |
| ER-09 | Show a working product, not a design or a prototype. | S-31 | MUST | D |
| ER-10 | Provide a live, accessible URL where the evaluation team can experience the product, and submit the complete link without shortening it. | S-35, F-05 | MUST | D, F |
| ER-11 | Provide user IDs and passwords that let evaluators explore the app. The form has no field for them and warns against passwords (F-11). Publish synthetic demo logins that unlock only a new, isolated sandbox: on the landing page, in the README, and optionally beside the hosting link (F-05). (v0.3: AMB-02 resolved by E0; the sandbox model was probed in E2. v0.2 read: "Provide user IDs and passwords that let evaluators explore the app. ⚠️ AMB-02".) | S-32, F-11 | MUST | D |
| ER-12 | Provide a GitHub repository with the complete source code, and submit the complete link without shortening it. | S-36, F-06 | MUST | R, F |
| ER-13 | Include the instructions needed to run the application. | S-37 | MUST | R |
| ER-14 | Submit through the Google Form and complete every required field, including the four product questions. | G-01, S-33, S-34, S-45, F-01–F-10 | MUST | F |
| ER-15 | Submit original work. Develop the idea and make the key decisions yourself, and never submit an existing product, a copied project or someone else's work. | S-39, S-40, S-43 | MUST | R, I |
| ER-16 | Disclose every template, open-source project and third-party component you use. | S-42 | MUST | R |
| ER-17 | Deliver a web application, a progressive web app or both. ⚠️ AMB-06 | S-30 | MUST | D |
| ER-18 | Keep the build achievable at zero cost. Free tools and hosting are acceptable. | S-44 | SHOULD | W |
| ER-19 | Treat the assignment as more than a coding exercise and cover everything around the product. | G-02, G-03 | MUST | W |
| ER-20 | Be ready for an interview on 15 Dec that is driven by the assignment and examines the code in person. | G-05, G-06, S-38 | MUST | I |

---

## 5. Implicit requirements

The sources do not say these outright, but they follow from them. Each row explains why.

| ID | Requirement | Derived from | Why it follows | Pri | Verify |
|---|---|---|---|---|---|
| IR-01 | A single evaluator can try the whole two-sided loop (meet, connect, talk) without waiting for anyone else. | S-32, S-35 | Dating needs two sides, and evaluators will "play around" in a short session with no real community present. | MUST | D |
| IR-02 | The product's distinctive value can be reached within minutes of opening the link. | S-24, S-35, G-04 | Evaluators review many submissions, so value hidden behind a long onboarding will go unseen. | MUST | D |
| IR-03 | Shared demo logins hold up when several evaluators use them at once or carelessly. | S-32 | The "some user ids" will be shared, and one evaluator's actions must not break another's view. | MUST | D |
| IR-04 | Any time-based mechanic, such as daily drops, expiring chats or scheduled events, can be shown in one sitting. | S-35 | Evaluators cannot wait a day to see the core idea work. | MUST\* | D |
| IR-05 | The product explains its own thesis (the problem, the audience and the difference) on the landing page and during onboarding. | S-24, S-26, G-04 | The reasoning needs to be visible where evaluators look first, not only in the form. | MUST | D |
| IR-06 | Monetisation can be seen and used in the product: a paid capability, its price and what it does. | S-16, S-31, F-08 | The form asks "which part of the app will you monetize?", which assumes a part of the app is monetised. | MUST | D |
| IR-07 | The revenue plan still works when most members never pay. | F-08 | The form states as a premise that users do not want to pay. | MUST | W |
| IR-08 | Acquisition is built into the product (sign-up funnel, invites, launch mechanism) and can be measured. | S-15, F-07 | "Getting users to sign up" is part of ownership, and claims about growth need data. (v0.3: the brief asks for "thinking about" sign-ups, so building and measuring a funnel is not mandatory. The demo shows the mechanism in synthetic form, and measuring it is a launch item. v0.2 priority: MUST.) | SHOULD | D, W |
| IR-09 | The product holds up legally as a real service, with an age gate, notices, consent, a grievance channel and account deletion. | S-17 | The legal implications need to show in the product, not only in writing. | MUST | D |
| IR-10 | Dating-specific safety is there from day one: blocking, reporting, moderation and control over who can contact you. | S-17, S-18 | Harassment and fraud are the biggest legal and retention risks in dating, so safety drives success. | MUST | D |
| IR-11 | Key decisions are recorded with their context, the alternatives considered, the choice made and its consequences. | S-26, G-06 | Evaluators and interviewers will dig into why you chose what you chose. | MUST | R, W, I |
| IR-12 | A dated journey log, with hours spent and evidence, is kept from the first day. | F-10 | The form asks for a day-by-day breakdown, and reconstructing one afterwards is unreliable. | MUST | W |
| IR-13 | Success is defined: one primary metric, supporting metrics and safety guardrails, all measured in the product. | S-18 | To "own its success" you need a definition of success and a way to measure it. | SHOULD | R, W |
| IR-14 | The version being evaluated stays stable: the same URL, a tagged release and no breaking deploys during evaluation. | S-35, F-05, G-04 | Evaluation could happen at any point between submission and the interview. | MUST | D, R |
| IR-15 | You can explain every part of the code, including code written by AI. | S-29, S-38, G-06 | The code is examined in person. Using AI is allowed, but you still own the result. | MUST | I |
| IR-16 | The repository is safe to publish (no secrets) and has everything needed to run it (example configuration, seed data). | S-36, S-37 | A shared repo containing secrets is a security incident, and a repo that won't run fails S-37. | MUST | R |
| IR-17 | The product works well both on phones and in desktop browsers. | S-30, S-35 | People date on their phones, but evaluators may open the link on a laptop. | MUST | D |
| IR-18 | Costs and capacity at scale are modelled. | S-11, F-07, F-08 | The scaling and monetisation answers need unit costs for a user base of a million. | SHOULD | W |
| IR-19 | Dating data and hiring data are kept apart, and eLitmus's corporate customers never see who uses the dating product. | S-03, S-09, S-17 | eLitmus's core business is placing these same users with employers. Mixing the two would harm both the users and the brand. | MUST | W, R |
| IR-20 | Any use of the eLitmus candidate base to find members is opt-in and based on consent. | S-09, S-11, S-15, S-17 | The data was collected for assessments and jobs, so dating is a new purpose (§8). | MUST | W |
| IR-21 | Prices suit price-conscious members early in their careers and fit eLitmus's commitment to affordability. | S-05, S-06, S-12 | eLitmus prices its test so that nobody is shut out for lack of money. | SHOULD | W |
| IR-22 | Claims about beating established apps rest on a written analysis of the market, including those apps' latest changes in India. | S-21, F-09 | Answering "why you will succeed against the established apps" needs evidence. | MUST | W |
| IR-23 | A specific target segment is named, starting from the 2020–23 eLitmus users. | S-11, F-09 | The form asks for the target segment, and the brief names the population. | MUST | W |
| IR-24 | There is a plan for the cold start and for getting enough people in each place. | S-11, S-15, F-07 | A dating product is only useful when enough compatible people are nearby. | MUST | W |
| IR-25 | The brand relationship between eLitmus and the dating product is decided, with reasons. | S-03, S-04, S-08 | A hiring brand trusted by quality-focused employers takes a brand risk by launching a dating app. | SHOULD | W |
| IR-26 | The details the form needs are ready: your eLitmus Candidate ID and registered email. | F-02, F-03 | Both are required fields. | MUST | F |
| IR-27 | The demo data is honest: synthetic profiles are labelled as such and never used to push purchases. | S-17, S-31 | Fake profiles used to drive sales are deceptive, and a working product should not depend on fakes passing as real people. | MUST | D |
| IR-28 | The product deals with gender imbalance and with the different safety needs of each side. | S-11, S-17 | The user base probably has far more men than women (ASM-05), which is the usual way dating apps fail. | SHOULD | W, D |
| IR-29 | Data from real strangers who find the public demo is handled responsibly. | S-17, S-35 | A live, accessible URL will be found by people outside the evaluation team. | MUST | D |
| IR-30 | Any AI help is disclosed, along with other third-party help. | S-29, S-39, S-42 | Using AI is allowed, and the rules on originality and disclosure imply being open about it. | SHOULD | R |

---

## 6. Functional requirements

These are capability requirements that any concept has to meet. Requirements specific to your concept go in §6.13 once HD-01 is approved. Each fit criterion is written so that it can be tested.

### 6.1 Accounts and access

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-ACC-01 | People register with at least one verified contact method before they can interact with other members. | An unverified account cannot express interest in anyone or send messages (test). | MUST | S-15, S-31; IR-08 |
| FR-ACC-02 | Members can sign in, stay signed in across reloads and sign out. Signing out ends the session on the server. | After sign-out, the old session token is rejected (test). | MUST | S-31 |
| FR-ACC-03 | Members can get back into their account without contacting support, through a password reset or passwordless sign-in. | Recovery takes 3 steps or fewer, and each link or code can be used once and expires within 15 minutes ⚠️. | MUST | S-31, S-35 |
| FR-ACC-04 | Duplicate accounts are blocked by normalising identifiers (case and whitespace; plus-addressing per policy ⚠️). | Registering `A@x.com` after `a@x.com` is refused or redirected to sign-in. | MUST | S-15, S-17 |
| FR-ACC-05 | The product resists automated sign-ups. | Sign-up is rate-limited per network address and device, with a bot challenge above a threshold. | SHOULD | S-17, S-35 |
| FR-ACC-06 | Members can pause their account (hide it) or delete it permanently from inside the product. | A paused account is hidden from discovery within 1 minute. Deletion follows FR-PRV-03. | MUST | S-17 |
| FR-ACC-07 | Member, moderator and admin roles are separate, each with only the permissions it needs. | A member's token cannot call moderator or admin operations (test). | MUST | S-17, S-18 |

### 6.2 Eligibility, notice and consent

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-ELG-01 | Only adults (18 and over) are admitted. Date of birth is collected before a profile is created, and anyone under 18 is refused. | A date of birth under 18 is refused, with no profile or photo stored. Exactly 18 is accepted (AC-05). | MUST | S-17; LR-01 |
| FR-ELG-02 | The privacy notice and terms are shown before any personal data is collected beyond what sign-up needs, and acceptance is recorded. | Each consent record holds the user, the notice version, the time and the method. | MUST | S-17; LR-02 |
| FR-ELG-03 | Consent for each optional use of data is asked for separately, on an opt-in basis. This covers marketing, precise location, sensitive attributes, AI processing and non-essential analytics. | No box is pre-ticked, each consent can be refused on its own, and the core product works without any of them. | MUST | S-17; LR-02, LR-10 |
| FR-ELG-04 | Any consent can be withdrawn as easily as it was given. | Withdrawing takes no more steps than granting, and processing inside the product stops within 1 minute. | MUST | S-17; LR-03 |
| FR-ELG-05 | Members accept the community guidelines during onboarding. | Onboarding cannot finish without acceptance, and the guidelines are always one link away. | SHOULD | S-17; LR-07 |
| FR-ELG-06 | Members are told when the notice or terms change materially and reminded of the rules from time to time. | In the demo, a new version triggers re-acceptance at the next sign-in. At launch, reminders go out at least every 3 months (LR-07). | SHOULD | S-17; LR-07 |

### 6.3 Profile and preferences

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-PRO-01 | Members create and edit a profile with fields defined by the approved thesis (HD-01). Only the minimum the thesis needs is mandatory. | Every field is justified in the data inventory (§10.1, DR-02). | MUST | S-14, S-24; DR-02 |
| FR-PRO-02 | If the thesis uses photos, uploads are validated, stripped of metadata and moderated. | Non-images and oversized files are rejected, stored copies have no EXIF or GPS data, and moderation follows HD-15. | MUST\* | S-17; SEC-05 |
| FR-PRO-03 | Members say who they want to meet, with inclusive options for gender and orientation ⚠️ HD-06. | A member of any listed gender or orientation can finish onboarding and see compatible candidates (FR-DEM-03). | MUST | S-14, S-17 |
| FR-PRO-04 | Members control who can see their profile and each optional field. | Pause is available, and every optional field has its own visibility setting. | MUST | S-17 |
| FR-PRO-05 | Sensitive attributes are optional, private by default and kept out of filters that exclude people unless HD-05 allows it ⚠️. | No sensitive attribute is required, and each is hidden by default. | MUST | S-17; LR-02 |
| FR-PRO-06 | Verification status is shown where verification exists (FR-SAF-05). | The badge appears only after a successful check and can be revoked. | COULD | S-24 |
| FR-PRO-07 | Members are guided towards a complete, useful profile. | A completeness indicator is shown, with prompts for empty fields. | COULD | S-15 |

### 6.4 Discovery and matching

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-MAT-01 | Discovery and matching work as defined by the approved thesis ⚠️ HD-01, and the mechanism passes the clone test. | AC-12 passes. | MUST | S-19, S-23, S-24 |
| FR-MAT-02 | Discovery never shows the member themselves; anyone blocked in either direction; paused, deleted or banned accounts; accounts hidden while under review; or anyone outside the stated preferences of either side. | Property tests over the seed data find no violations. | MUST | S-17; IR-10 |
| FR-MAT-03 | By default, private contact needs both sides to opt in ⚠️ HD-16. | Two members who have not matched cannot message each other (AC-07). | MUST | S-17 |
| FR-MAT-04 | Each pair gets exactly one match, even when both act at the same moment. | Mutual interest at the same moment creates one match and one conversation (test). | MUST | S-31 |
| FR-MAT-05 | Either member can unmatch at any time, which removes the conversation for both. | After unmatching, neither member can open the conversation or send a message. | MUST | S-17 |
| FR-MAT-06 | When there is no one to show, the product says so honestly and offers a next step. | The empty state explains why and offers an action, such as widening preferences, inviting friends or joining a waitlist. It never shows fake profiles. | SHOULD | S-15, S-31 |
| FR-MAT-07 | Visibility is spread fairly. Inactive members fade out, and no member stays shown to everyone, or to no one, indefinitely. | An exposure-concentration metric is reported, such as the share of impressions going to the top 10% of profiles. | SHOULD | S-23 |
| FR-MAT-08 | If the product uses location, it uses coarse location and shows distance only in bands (SEC-04). | API responses never contain coordinates or exact distances (AC-15). | MUST\* | S-17; SEC-04 |
| FR-MAT-09 | Members can see why a candidate is being shown to them. | Every recommendation has a reason the member can view. | COULD | S-23, S-26 |

### 6.5 Communication

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-MSG-01 | Matched members can talk inside the product without revealing phone numbers or email addresses. | No contact identifier appears in the interface or the API. | MUST | S-14, S-17 |
| FR-MSG-02 | Each message is delivered once, in order, and the history is kept. | A retried send does not create a duplicate, and the order stays the same after reloading. | MUST | S-31 |
| FR-MSG-03 | Every conversation offers block, report and unmatch. | Each is reachable in 2 taps or fewer from the conversation. | MUST | S-17 |
| FR-MSG-04 | Messages arrive in near real time with unread indicators, and the experience degrades gracefully. | Delivery takes 2 seconds or less at the 95th percentile when both members are online (NFR-PERF-03). If the live channel fails, the product falls back to periodic refresh. | SHOULD | S-31, S-35 |
| FR-MSG-05 | Media in chat is restricted, either disallowed or blurred until the recipient chooses to view it ⚠️ HD-15. | Unsolicited images are never shown unblurred by default. | SHOULD | S-17 |
| FR-MSG-06 | The product shows a safety tip on risky patterns, such as early requests for money, payment IDs or links to other platforms. | A tip appears when a pattern is detected. Messages are never blocked without moderation. | COULD | S-17 |
| FR-MSG-07 | The rate of messages and of new conversations is limited. | Limits are configurable, and going over them returns a clear error. | MUST | S-17 |

### 6.6 Safety, trust and moderation

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-SAF-01 | Members can block anyone at any time. Blocking takes effect immediately and works in both directions. | AC-08 passes. | MUST | S-17 |
| FR-SAF-02 | Members can report a profile, photo or message under a category and add an optional note, and the product saves a snapshot as evidence. Categories: intimate imagery or nudity, impersonation, harassment, scam or fraud, suspected minor, hate, spam, other. | Each report stores the category, reporter, target, snapshot and timestamps. | MUST | S-17; LR-07 |
| FR-SAF-03 | Content or profiles reported in high-severity categories (intimate imagery or nudity, impersonation, suspected minor) are hidden automatically until a moderator reviews them. | Hidden from every other member within 1 minute of the report (AC-09). The IT Rules as amended in 2026 require removal within **2 hours** only for complaints about content that exposes private areas, shows nudity or sexual acts, or impersonates someone, including morphed images (Rule 3(2)(b); MeitY FAQ). An automatic interim hide is how a solo operator meets that window without round-the-clock staff. "Suspected minor" reports are hidden as a safety measure, not under the 2-hour rule. The other deadlines (36 hours, 7 days, 3 hours for orders) still need a reachable person (LR-07). (v0.3 correction. v0.2 read: "This meets the 2-hour legal deadline without round-the-clock staff.") | MUST | S-17; LR-07 |
| FR-SAF-04 | Moderators get a queue ordered by severity. They can dismiss, warn, remove content, suspend, ban or restore. Each item shows a countdown to its response deadline, every action is logged, and the reporter is told the outcome. | Every action is logged with who took it, why and when. Deadlines follow LR-07. | MUST | S-17, S-18; LR-07 |
| FR-SAF-05 | Members can prove they are real using the method chosen in HD-04, and verified members get a visible badge ⚠️. | Verified status cannot be self-declared. | SHOULD | S-17, S-24 |
| FR-SAF-06 | A safety centre gives dating-safety guidance, explains how to report, and lists the emergency number (112) and cybercrime contacts (1930, cybercrime.gov.in). | It is reachable from every screen in 2 taps or fewer. | MUST | S-17 |
| FR-SAF-07 | Obvious attempts to come back after a ban are detected. | Re-registering with a banned normalised identifier is refused. | SHOULD | S-17 |
| FR-SAF-08 | A grievance channel names a Grievance Officer contact and gives each complaint a ticket ID and a status. | A complaint gets an ID and an acknowledgement immediately, and its status can be seen (LR-07). | MUST | S-17; LR-07 |
| FR-SAF-09 | Members can appeal moderation actions. | The appeal option is linked from the notice of action. | SHOULD | S-17; LR-07 |
| FR-SAF-10 | If it fits the thesis, the product offers date-safety tools, such as sharing date plans with a trusted contact. | The tool works from a demo persona. | COULD | S-17, S-24 |

### 6.7 Monetisation

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-MON-01 | A free tier delivers the core value of the product. | A free member can complete the whole core loop: discover, connect and talk. | MUST | F-08; IR-07 |
| FR-MON-02 | At least one paid capability is visible in the product, with clear value, and is enforced on the server. | The paywall can be reached in the demo, and the API refuses premium actions without an entitlement (test). | MUST | S-16, F-08; IR-06 |
| FR-MON-03 | A sandbox purchase works end to end: choose a plan, check out, get confirmation verified by the server, receive the entitlement and see a receipt in the purchase history ⚠️ HD-08. | AC-10 passes. | SHOULD | S-16, S-31; IR-06 |
| FR-MON-04 | Before payment, the member sees the price in INR including taxes, the billing period, the renewal terms, how to cancel and the refund policy. | All five are visible on the checkout screen (AC-10). | MUST | S-17; LR-10 |
| FR-MON-05 | Cancelling is as easy as buying, and no dark patterns are used (Appendix D). | Cancelling takes no more steps than buying, and the Appendix D checklist passes. | MUST | S-17; LR-10 |
| FR-MON-06 | Members are told before a trial turns into a paid plan and before each renewal. | A notice goes out before every charge. At launch this follows the RBI pre-debit rules (LR-11). | MUST | S-17; LR-10, LR-11 |
| FR-MON-07 | Payment state stays consistent: processing is idempotent, callbacks are signature-checked and pending payments are reconciled. | A replayed callback never grants anything twice, and a pending payment is either resolved or expires (test). | MUST | S-31; SEC-15 |
| FR-MON-08 | Safety exceptions are never for sale. Paying cannot get around blocks, mutual opt-in, the age gate or moderation. | Every paid feature is reviewed against FR-MAT-02, FR-MAT-03 and FR-SAF-01. | MUST | S-17; NFR-ETH-01 |
| FR-MON-09 | The revenue funnel is measured: paywall views, checkout starts, purchases, renewals and cancellations. | The events appear in analytics (NFR-OBS-03). | SHOULD | S-18, F-08 |
| FR-MON-10 | Revenue that doesn't come from member payments (such as partnerships, sponsored events or B2B) is shown in the product or documented ⚠️ HD-07. | It is covered in the F-08 answer, and anything sponsored in the product is clearly labelled. | COULD | S-08, S-09, F-08 |

### 6.8 Growth and acquisition

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-GRO-01 | A public landing page says who the product is for, what problem it solves and how it differs, with one clear call to action. | In a test with 5 people, a first-time visitor can state the value proposition after 10 seconds ⚠️. | MUST | S-15, S-24, S-26; IR-05 |
| FR-GRO-02 | Members can invite others or refer them, and each sign-up is credited to whoever invited them. | Signing up through an invite link is credited to the inviter (test). | SHOULD | S-15, F-07 |
| FR-GRO-03 | A launch mechanism gets enough people in one place, consistent with the thesis ⚠️ HD-01. It could gate by community, city or cohort, or use a waitlist. | The mechanism can be demonstrated and is explained in the F-07 answer. | SHOULD | S-15, F-07; IR-24 |
| FR-GRO-04 | Analytics cover every step from first visit to retained member. | Each funnel stage defined under IR-13 can be measured. | SHOULD | S-15, S-18 |
| FR-GRO-05 | Onboarding through the eLitmus channel is simulated, for example an invite from an eLitmus email, and clearly labelled as a simulation ⚠️ ASM-02. | It is labelled "simulated" and uses no real eLitmus data. | COULD | S-09, S-11 |
| FR-GRO-06 | Shared links show link previews and basic search metadata. | A share card appears in common messaging apps. | COULD | S-15 |

### 6.9 Notifications

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-NOT-01 | Members get in-app notifications for new matches, new messages and moderation outcomes. | The badge or inbox updates without a reload where the browser allows it. | SHOULD | S-31 |
| FR-NOT-02 | Email notifications can be switched on or off for each type and are rate-limited. | Each type has its own unsubscribe, and there is a daily cap. | COULD | S-15 |
| FR-NOT-03 | Web push works for members who install the PWA. | It is opt-in and works on supported browsers. | COULD | S-30 |
| FR-NOT-04 | Transactional messages (verification, security, billing) are kept separate from marketing, and marketing is sent only with opt-in. | Sending marketing requires a consent record (test). | MUST | S-17; LR-02 |

### 6.10 Privacy self-service

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-PRV-01 | Members can see a summary of the personal data held about them and how it is used. | A "My data" page lists the categories and purposes. | SHOULD | S-17; LR-03 |
| FR-PRV-02 | Members can correct and update their personal data. | Edits show up immediately. | MUST | S-17; LR-03 |
| FR-PRV-03 | When a member deletes their account, the profile disappears from every surface at once and data is purged on the retention schedule. The member is told what is kept, why and for how long. | AC-11 passes. | MUST | S-17; LR-03, LR-06 |
| FR-PRV-04 | Privacy and grievance contacts are provided. | They are linked from settings and the page footer. | MUST | S-17; LR-03, LR-07 |
| FR-PRV-05 | Members can nominate someone to exercise their rights if they die or become incapacitated (a DPDP right). | Documented for launch. | COULD | S-17; LR-03 |

### 6.11 Administration and operations

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-ADM-01 | An operations dashboard shows sign-ups, activation, matches, conversations, reports, missed response deadlines and sandbox revenue. | It is visible to admins and updated at least daily. | SHOULD | S-18 |
| FR-ADM-02 | Kill switches can pause new sign-ups, disable uploads or put the app in read-only mode. | Each switch takes effect within 1 minute without a redeploy. | MUST | S-35, S-44; NFR-CST-02 |
| FR-ADM-03 | Every privileged action is written to an audit log: moderation, data access and configuration changes. | The log is append-only and viewable by admins. | MUST | S-17; LR-04 |
| FR-ADM-04 | Pricing, limits and feature flags can be changed through configuration. | Changes take effect without a redeploy. | SHOULD | S-16 |
| FR-ADM-05 | Data-rights requests and law-enforcement requests go through a tracked workflow. | The demo keeps a log of requests, and the launch process is documented. | COULD | S-17; LR-03, LR-16 |

### 6.12 Evaluation and demo support

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-DEM-01 | Demo personas are set up in advance to cover the main states (Appendix E). | Every persona can sign in and shows the state it is meant to show. | MUST | S-32, S-35; IR-01 |
| FR-DEM-02 | At least two demo personas are paired, so one evaluator can play both sides using two browsers or a private window. | AC-03 passes. | MUST | S-32; IR-01 |
| FR-DEM-03 | The synthetic population is large and varied enough (genders, orientations, ages, cities) that any profile an evaluator creates sees candidates. | There are at least 10 candidates for every supported combination of preferences ⚠️. | MUST | S-35; IR-01 |
| FR-DEM-04 | Synthetic profiles are labelled as demo profiles. They never use real people's photos, any AI-generated images are labelled, and they are never used to drive purchases. | A "demo profile" label is visible, image licences are recorded and LR-08 is met. | MUST | S-17; IR-27, LR-08 |
| FR-DEM-05 | The demo can be reset to its standard state on demand and on a schedule, and evaluators are kept separate from each other where practical. | AC-17 passes. | MUST | S-32; IR-03 |
| FR-DEM-06 | Time-based mechanics can be fast-forwarded, for demo personas only. | A demo control moves the state forward, and ordinary members can't use it. | SHOULD\* | S-35; IR-04 |
| FR-DEM-07 | The landing or login page offers one-click demo sign-in, and the README lists the credentials too ⚠️ HD-11. This resolves AMB-02. | AC-02 passes. | SHOULD | S-32, F-11 |
| FR-DEM-08 | Scripted demo responders, clearly labelled as bots, keep conversations feeling alive. | The bot label is visible in chat. | COULD | S-35 |
| FR-DEM-09 | A "demo build" notice tells real visitors not to upload real photos or personal data, and shows them how to delete their account. | The notice appears on the sign-up and upload screens. | MUST | S-17, S-35; IR-29 |
| FR-DEM-10 | A short evaluator guide, in the app and in the README, says what to try and in what order, in 5 minutes or less. | The guide exists and links to the personas. | SHOULD | S-26, S-35 |

### 6.13 Differentiation (placeholders filled in after HD-01)

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-DIFF-01 | The core differentiating capability is specified in an approved product thesis (Appendix A) ⚠️ HD-01. | The thesis is approved and FR-DIFF rows are added beneath it. | MUST | S-19, S-20, S-21, S-22, S-23, S-24, S-25 |
| FR-DIFF-02 | Each differentiating capability records the user problem and the evidence for it, the convention it challenges, a falsifiable hypothesis and the metric that tests it. | All four are present for every capability. | MUST | S-21, S-22, S-23, S-26, F-09 |
| FR-DIFF-03 | The differentiating experience can be reached from a demo persona within 3 minutes. | NFR-USE-01 is met. | MUST | S-24, S-35 |

### 6.14 Conditional: AI features (these apply only if HD-14 adopts AI in the product)

| ID | Requirement | Fit criterion | Pri | Trace |
|---|---|---|---|---|
| FR-AI-01 | Members are told wherever AI shapes what they see or write. | A label or explanation appears at the point of use. | MUST\* | S-17 |
| FR-AI-02 | Personal data goes to a third-party AI service only under consent that covers it. Data is kept to the minimum, sensitive attributes and messages are never sent without explicit opt-in, and the provider has been confirmed not to train on it. | A data-flow table lists every field sent. | MUST\* | S-17; LR-02 |
| FR-AI-03 | Text written by members is treated as data, never as instructions to the AI, so prompt injection doesn't work. | Red-team prompts placed in bios do not change how the system behaves (test). | MUST\* | S-17; SEC-06 |
| FR-AI-04 | When AI is unavailable or out of quota, the feature falls back gracefully. | The feature switches to a path that doesn't use AI. | MUST\* | S-35, S-44 |
| FR-AI-05 | Synthetic images or media that look real are labelled, as the IT Rules have required since 2026. | Every such item carries a visible label. | MUST\* | S-17; LR-08 |
| FR-AI-06 | AI use is capped per member per day to stay within free quotas. | The caps are enforced and usage is logged. | MUST\* | S-44 |
| FR-AI-07 | AI output is evaluated offline for quality, bias and safety before members see it. | An evaluation set and its results are in the repo. | SHOULD\* | S-26 |

---

## 7. Non-functional requirements

### 7.1 Availability and reliability

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-AVL-01 | The submitted URL stays live from submission until at least 22 Dec 2026, a week after the interview ⚠️ HD-13. | An external check every 5 minutes succeeds for the whole period. | MUST | S-35, G-05; IR-14 |
| NFR-AVL-02 | Uptime is monitored from outside, and failures alert the owner. | An alert arrives within 10 minutes of an outage. | MUST | S-35 |
| NFR-AVL-03 | The first visit after the app has been idle still looks alive ⚠️. | Landing content appears within 3 seconds. The app becomes interactive within 10 seconds as a target and 60 seconds at worst, and shows that it is waking up in the meantime. | MUST | S-35, G-04 |
| NFR-AVL-04 | The demo state can be rebuilt from scripts or backups. | A full restore takes 30 minutes or less and is rehearsed once before submission. | MUST | S-35 |
| NFR-AVL-05 | No dependency's free allowance expires, goes to sleep for good or runs out before the end of the availability window. | A dependency register lists every service's limits and expiry dates. | MUST | S-35, S-44 |
| NFR-AVL-06 | After submission, production changes only through tagged releases that pass a smoke check. | The README names the release tag, and a smoke log is kept for each deploy. | MUST | S-35, G-04; IR-14 |

### 7.2 Performance

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-PERF-01 | The landing page and core screens score "good" on Core Web Vitals on a mid-range Android phone over 4G ⚠️. | LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less, measured in a lab test. | SHOULD | S-35 |
| NFR-PERF-02 | The app responds quickly once warmed up ⚠️. | Server time for core operations is 500 ms or less at the 95th percentile with 25 concurrent users. | SHOULD | S-35 |
| NFR-PERF-03 | Messages arrive promptly ⚠️. | 2 seconds or less at the 95th percentile when both members are online. | SHOULD | S-31 |
| NFR-PERF-04 | Images are served efficiently. | Resized versions are used, and lists never load full-size originals. | SHOULD | S-35, S-44 |

### 7.3 Usability and time to value

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-USE-01 | The differentiated experience can be reached quickly ⚠️. | 3 minutes or less from a demo persona and 7 minutes or less from a fresh sign-up, timed with 3 people. | MUST | S-24, S-35; IR-02 |
| NFR-USE-02 | The app works on phones and on desktops. | It is usable at widths from 360 px to 1440 px, with no horizontal scrolling. | MUST | S-30, S-35; IR-17 |
| NFR-USE-03 | Every empty, loading and error state is designed. | A walkthrough never hits a blank screen or a raw error message. | SHOULD | S-31 |
| NFR-USE-04 | The copy is plain and fits Indian users. | Text is in English, prices use ₹ and INR, times are in IST, and dates look like 29 Nov 2026. | SHOULD | S-11 |

### 7.4 Compatibility

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-CMP-01 | The app supports the latest two versions of Chrome (Android and desktop), Safari (iOS and macOS), Edge and Firefox. | The smoke test passes on each. | MUST | S-30, S-35 |
| NFR-CMP-02 | The app can be installed as a PWA and has an offline shell. | An install prompt and an offline page both work. | COULD | S-30 |

### 7.5 Accessibility

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-A11Y-01 | The core flows meet WCAG 2.2 level AA. | An automated audit finds no critical issues, and sign-up, discovery and chat can be done with the keyboard alone. | SHOULD | S-35 |

### 7.6 Scalability

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-SCL-01 | A documented path takes the product from evaluation load to more than 1M addressable users. It names the first bottlenecks and how each will be relieved. | It appears in the F-07 answer and the architecture document. | MUST | S-11, F-07 |
| NFR-SCL-02 | No design choice limits the product to one server or one city, such as unbounded queries, state held only in memory, or discovery that scans every member. | It passes an architecture review checklist. | SHOULD | S-11 |
| NFR-SCL-03 | Capacity assumptions are stated explicitly: registered members, monthly and daily active members, and messages per day. | A table in the F-07 answer covers them. | SHOULD | S-11, F-07 |

### 7.7 Cost

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-CST-01 | The evaluation deployment costs ₹0 a month. | Billing shows zero, and either no card is on file or hard caps prevent overage charges. | SHOULD | S-44 |
| NFR-CST-02 | Runaway usage is prevented with caps and kill switches. | FR-ADM-02 works. | MUST | S-44 |
| NFR-CST-03 | The cost per monthly active member is modelled at 10k, 100k and 1M members. | A table covers it in the F-07 and F-08 answers. | SHOULD | F-07, F-08; IR-18 |

### 7.8 Maintainability and reproducibility

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-MNT-01 | The app runs locally from a fresh clone by following the README ⚠️. | On a clean machine with the listed prerequisites it is running in 15 minutes or less, with seed data loaded (AC-13). | MUST | S-37 |
| NFR-MNT-02 | Configuration comes from environment variables with a documented example file, and the history contains no secrets. | A secret scan of the full history comes back clean. | MUST | S-36; SEC-08 |
| NFR-MNT-03 | The codebase is readable, with a consistent structure, linting and formatting, and meaningful commits. | Lint passes, and the commit history shows the work progressing. | SHOULD | S-38, G-06 |
| NFR-MNT-04 | A third-party inventory lists the libraries, templates, open-source projects, assets and AI tools used, each with its licence. | It lives in `docs/THIRD_PARTY.md` or a README section. | MUST | S-42; ER-16 |
| NFR-MNT-05 | The repo includes an architecture overview and decision records. | A docs folder exists, using the template in Appendix B. | SHOULD | S-26, S-38; IR-11 |

### 7.9 Quality assurance

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-QA-01 | Automated tests cover the invariants: the age gate, mutual opt-in, blocking, visibility rules, authorisation on private resources, entitlements, and idempotent matching and payments. | The tests pass in continuous integration. Proposed MUST (REQUIREMENTS_REVISIONS.md RV-46). | SHOULD | S-31, S-38 |
| NFR-QA-02 | A smoke checklist is run on the production URL after every deploy. | The results are logged and feed into the F-10 answer. | MUST | S-35, F-10 |
| NFR-QA-03 | Tests run automatically on every push. | A CI badge or log shows it. | COULD | S-38 |

### 7.10 Observability

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-OBS-01 | Events are logged in a structured form with request IDs. Secrets, codes, message bodies and precise locations are never logged. | Checked by a log review. | SHOULD | S-17; SEC-13 |
| NFR-OBS-02 | Errors are captured and trigger alerts. | An error dashboard exists. | SHOULD | S-35 |
| NFR-OBS-03 | Product analytics cover the metrics from IR-13, collected first-party in a way that protects privacy. | The events are defined, and there are no third-party advertising trackers. | SHOULD | S-18; IR-13, DR-07 |

### 7.11 Data integrity

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-INT-01 | Expressions of interest, matches, messages and payments are idempotent and unique. | Submitting the same thing twice has a single effect. | MUST | S-31 |
| NFR-INT-02 | Blocking, unmatching and deletion carry through consistently everywhere. | Property tests find nothing left visible that shouldn't be. | MUST | S-17 |
| NFR-INT-03 | Times are stored in UTC and shown in IST. | Time-based mechanics behave correctly across midnight IST (test). | SHOULD | S-31 |

### 7.12 Ethics and fairness

| ID | Requirement | Target / fit criterion | Pri | Trace |
|---|---|---|---|---|
| NFR-ETH-01 | No dark patterns and no fake activity, such as fake likes, fake views or false "online now" badges. | The Appendix D audit passes. | MUST | S-17; LR-10 |
| NFR-ETH-02 | Caste, religion and skin tone are left out of ranking and filters, unless HD-05 approves an explicit preference that the member sets ⚠️. | The inputs to ranking are documented. | SHOULD | S-17 |
| NFR-ETH-03 | The product is inclusive by default in its copy and imagery, across gender, orientation, body type and disability ⚠️ HD-06. | Checked by a content review. | SHOULD | S-14 |
| NFR-ETH-04 | Prices stay within reach of members early in their careers, in line with eLitmus's commitment to affordability. | The price points are justified in the F-08 answer. | SHOULD | S-06, S-12; IR-21 |

---

## 8. Legal and regulatory requirements

> This is not legal advice. The facts below are as of 29 Nov 2026 and should be checked with counsel before a real launch. The Pri column applies to the **Demo** column. The **Launch** column feeds your form answers and any future real launch.

### 8.1 Status snapshot

| Instrument | Status on 29 Nov 2026 | Why it matters here |
|---|---|---|
| Digital Personal Data Protection (DPDP) Act 2023 and DPDP Rules 2025 | The Rules were notified on 13 Nov 2025. The consent-manager rules apply from 13 Nov 2026. Most duties, covering notice, security safeguards, breach reporting, retention, children's data and the rights of data principals, apply from 13 May 2027. A January 2026 proposal to shorten this to 12 months had still not been notified as of 23 Nov 2026, according to compliance trackers. | This is the core privacy regime for any launch in 2027, so design for it now. |
| IT Act s.43A and SPDI Rules 2011 | These stay in force until DPDP's main phase begins. | They apply today to a body corporate such as eLitmus, and they treat sexual orientation, passwords and financial information as sensitive. |
| IT (Intermediary Guidelines) Rules 2021, as amended in 2022, 2023 and Feb 2026 | The 2026 amendment has been in force since 20 Feb 2026. It sets 3 hours for court or government orders, 2 hours for complaints about intimate images, 7 days for grievances and 36 hours for complaints about unlawful content. It also requires labels on AI-generated content and reminders to users every 3 months. | A dating app is an intermediary that hosts user content and messages. |
| CERT-In Directions 2022 | In force since 27 Jun 2022. Incidents must be reported within 6 hours, and IT system logs kept for 180 days in India. | They govern incident response and where logs are kept at launch. |
| Consumer Protection Act 2019 and E-Commerce Rules 2020 | A grievance officer must acknowledge complaints within 48 hours and resolve them within 1 month. | Paid subscriptions count as e-commerce in services. |
| CCPA Guidelines for Prevention and Regulation of Dark Patterns 2023 | They specify 13 dark patterns. An advisory in June 2025 asked platforms to audit themselves within 3 months. | They apply to paywalls, trials, renewals and cancellations. |
| RBI Digital Payments E-mandate Framework 2026 | Consolidated in April 2026. A mandate is authenticated once, after which recurring debits up to ₹15,000 go through without extra authentication. Pre-debit notifications are required. | It governs auto-renewing subscriptions at launch. |
| Online Matrimonial and Dating Services (Promotion and Regulation) Bill 2026 | Introduced in the Lok Sabha on 6 Feb 2026 and still under deliberation, so it is not law. It would prohibit casual dating services and add a regulatory framework. | It is a positioning risk for "casual" products. Keep watching it. |
| Recommendation of the Parliamentary Committee on Empowerment of Women (Mar 2026) | It recommends mandatory user verification (KYC), stricter licensing and robust age verification for dating platforms. It is not binding. | It shows which way verification requirements are heading. |

### 8.2 Requirements

| ID | Requirement | Basis | Demo (submission) | Launch | Pri | Trace |
|---|---|---|---|---|---|---|
| LR-01 | Adults only. | Indian Contract Act (a minor's agreement is void); DPDP s.9; IT Rules r.3(1)(b) | A date-of-birth gate before profile creation, and terms stating 18+ (FR-ELG-01). | An age-assurance approach, and tracking of proposals to make verification mandatory for dating users. | MUST | S-17 |
| LR-02 | Notice and consent. | DPDP ss.5–6 and Rule 3; SPDI Rules 2011 until May 2027 | A plain-language, itemised notice, separate opt-ins and a consent ledger (FR-ELG-02, FR-ELG-03). | The notice offered in English or any Eighth Schedule language, and written consent for sensitive personal data under SPDI until DPDP's main phase. | MUST | S-17 |
| LR-03 | The rights of data principals. | DPDP ss.6(4), 11–14; Rule 14 | A data summary, correction, deletion, consent withdrawal and contacts (FR-PRV-01, FR-PRV-02, FR-PRV-03, FR-PRV-04). | Tracked requests, grievances answered within 90 days, and nomination (FR-PRV-05). | MUST | S-17 |
| LR-04 | Security safeguards. | DPDP s.8(5) and Rule 6; SPDI Rule 8 | The baseline in §9. | Encryption or masking, access control, monitoring, backups, logs kept for at least 1 year, and contracts with processors. | MUST | S-17 |
| LR-05 | Breach response. | DPDP s.8(6) and Rule 7; CERT-In Directions 2022 | A written runbook (SEC-19). | Tell affected members and the Board without delay, send the Board a detailed report within 72 hours, and report to CERT-In within 6 hours. | MUST | S-17 |
| LR-06 | Retention and erasure ⚠️ HD-09. | DPDP s.8(7) and Rule 8; IT Rules r.3(1)(h); CERT-In Directions | A retention schedule, immediate hiding on deletion and a scheduled purge (DR-04). | Reconcile the conflicting periods in §8.3, with legal sign-off. | MUST | S-17 |
| LR-07 | Intermediary due diligence. | IT Act s.79; IT Rules 2021 as amended up to Feb 2026 | Published terms, privacy policy and community rules. A grievance page naming an officer, with ticket IDs and response deadlines. Automatic hiding of high-severity reports (FR-SAF-03, FR-SAF-08). | A staffed grievance officer who acknowledges within 24 hours and resolves within 7 days, handles unlawful-content complaints within 36 hours, intimate-image complaints within 2 hours, and court or government orders within 3 hours. Information given to authorised agencies within 72 hours of an order. Users reminded of the rules at least every 3 months and told how to appeal to the Grievance Appellate Committee. | MUST | S-17 |
| LR-08 | AI-generated content. | IT Rules amendment in force since 20 Feb 2026 | AI-generated seed images are labelled, and the terms prohibit unlawful synthetic content (FR-DEM-04, FR-AI-05). | Processes for labelling and taking down synthetic media, plus technical safeguards if the product generates media itself. | MUST | S-17 |
| LR-09 | Scale thresholds. | IT Rules (a significant social media intermediary has 50 lakh registered users in India); DPDP s.10 | Nothing needed. | At the threshold, plan for a chief compliance officer, a nodal contact, a resident grievance officer, monthly compliance reports and voluntary user verification. The product could also be designated a Significant Data Fiduciary. | SHOULD | S-11, S-17 |
| LR-10 | Consumer protection and dark patterns. | Consumer Protection Act 2019; E-Commerce Rules 2020; CCPA Dark Patterns Guidelines 2023 | The full price and terms are shown before payment, cancelling is easy, and the Appendix D audit passes (FR-MON-04, FR-MON-05). | A grievance officer for consumer complaints who acknowledges within 48 hours and resolves within 1 month, the required seller disclosures, and periodic self-audits for dark patterns. | MUST | S-16, S-17 |
| LR-11 | Payments. | RBI Digital Payments E-mandate Framework 2026; onboarding with a payment aggregator | Sandbox only, and no card data is handled (SEC-15). | Onboard with a payment aggregator. Auto-renew through authenticated mandates with pre-debit notices; renewals above ₹15,000 need fresh authentication. | MUST | S-16, S-17 |
| LR-12 | Prices include tax, and invoices are issued. | Consumer protection law; GST law | Prices are shown including tax. | GST registration and compliant invoices. | SHOULD | S-16, S-17 |
| LR-13 | Use of eLitmus candidate data ⚠️ HD-17. | DPDP purpose limitation and consent (ss.4–7); SPDI Rules | No real eLitmus data is used. | Fresh opt-in before any outreach about dating, no assessment data imported without explicit consent, and no dating data shared with hiring systems (DR-05). | MUST | S-09, S-11, S-17 |
| LR-14 | Intellectual property and licences ⚠️ HD-03. | Copyright Act 1957; Trade Marks Act 1999; open-source licences | A licence inventory (NFR-MNT-04), only licensed or generated images, no competitors' marks or assets, and eLitmus marks only if approved. | Trademark clearance for the product name. | MUST | S-17, S-42 |
| LR-15 | Messaging channels. | TRAI rules on commercial communication (DLT); DPDP consent | No SMS, and only transactional email (FR-NOT-04). | DLT registration before sending any SMS, and marketing only with opt-in. | SHOULD | S-15, S-17 |
| LR-16 | Working with law enforcement. | IT Act ss.66C, 66D, 66E, 67, 67A; Bharatiya Nyaya Sanhita 2023 | The terms prohibit impersonation, identity theft, abuse of intimate images, obscenity, harassment and fraud, and evidence is kept with each report (FR-SAF-02). | A process for law-enforcement requests and for preserving evidence. | MUST | S-17 |
| LR-17 | Children. | DPDP s.9 | Minors are excluded. A confirmed minor's account is suspended and purged, keeping only the minimum (EC-02). | The same, plus no tracking of children and no targeted ads aimed at them. | MUST | S-17 |
| LR-18 | Hosting location and data transfers. | DPDP s.16; CERT-In Directions (logs kept in India) | Record where the data is hosted (DD-06). | Check for any government restrictions on destinations, and keep CERT-In logs in India. | SHOULD | S-17, S-44 |
| LR-19 | Watching for regulatory change. | The 2026 dating Bill; the committee recommendation of Mar 2026; proposals to change the DPDP timeline | Keep a watchlist in the docs, and list the risks in the F-07 answer. | Review every quarter. | SHOULD | S-17, F-07 |

### 8.3 Conflicts that need a decision

1. **Erasure versus retention ⚠️ HD-09.** DPDP requires data to be erased once its purpose is served or consent is withdrawn, unless another law requires keeping it. But DPDP Rule 8(3) requires keeping personal data, traffic data and logs for at least a year for certain listed purposes. The IT Rules (r.3(1)(h)) require keeping registration information for 180 days after an account is closed. CERT-In requires 180 days of logs, kept in India. **Proposal:** when a member deletes their account, remove everything from member-facing surfaces at once and purge profile content and photos within 30 days. Keep a minimal record with restricted access (identifiers, timestamps, moderation history and security logs) for 1 year, then purge it.
2. **Moderation versus message privacy.** Moderators may read a conversation only when it has been reported, and only the reported part. Every access is logged (SEC-10).
3. **Verification versus data minimisation.** Stronger identity checks mean collecting more sensitive data. Prefer checks that keep only the result, not the raw selfie or document (HD-04, DR-08).
4. **Safety versus the web form factor.** Browsers cannot block screenshots (CON-11). Rely on design deterrents (SEC-14) and fast takedown (FR-SAF-03) instead.
5. **Transparency versus gaming the system.** Explaining recommendations (FR-MAT-09) can help bad actors game the ranking. Explain the reasons for a recommendation, not the weights behind it.

---

## 9. Security requirements and threat model

### 9.1 Assets and adversaries

- **Assets:** identities and credentials, photos, messages, location, preferences (including orientation), reports and evidence, payment records, consent records, admin capabilities and the integrity of the demo.
- **Adversaries:**
  - romance and investment scammers, and people attempting sextortion
  - stalkers and harassers, including ex-partners
  - scrapers and data brokers
  - bots and spammers
  - curious evaluators probing security
  - moderators who misuse access or whose accounts are compromised
  - opportunists scanning public repos for secrets

### 9.2 Dating-specific threats

| Threat | Example | Controls |
|---|---|---|
| Location trilateration | An attacker fakes several positions and uses exact distances to work out where a member is | SEC-04 |
| Insecure direct object references and enumeration | Changing an ID in a request returns someone else's messages or photos | SEC-03, SEC-12 |
| Photo metadata leaks | GPS data in a photo's EXIF reveals a member's home | SEC-05 |
| Account takeover | Credential stuffing, or brute-forcing a one-time code | SEC-02, SEC-07 |
| Stored cross-site scripting | A script in a bio runs in the browsers of people who view it | SEC-06 |
| Sextortion and abuse of intimate images | Intimate images are shared and then used as a threat | FR-SAF-03, FR-MSG-05, SEC-14 |
| Romance and investment scams | Requests for money after building rapport | FR-MSG-06, FR-SAF-02 |
| Scraping | Profiles downloaded in bulk | SEC-12 |
| Block evasion | Making a new account after being blocked | FR-SAF-07 |
| Insider misuse | A moderator browses private chats | SEC-09, SEC-10 |
| Secret leakage | API keys committed to a public repo | SEC-08 |
| Payment tampering | The client sends a lower price or a different plan | SEC-15 |
| Server-side request forgery | Link previews fetch internal addresses | SEC-17 |
| Supply-chain attacks | AI suggests a package that doesn't exist or is a typosquat | SEC-11 |
| Demo abuse | Shared credentials are used to change persona passwords or vandalise data | SEC-09, FR-DEM-05 |

### 9.3 Requirements

| ID | Requirement | Pri | Trace |
|---|---|---|---|
| SEC-01 | The app uses HTTPS only, with secure cookies and HSTS. | MUST | S-17, S-35 |
| SEC-02 | Authentication is strong: adaptive salted password hashing or passwordless sign-in, throttling, single-use codes that expire, and no way to find out which accounts exist. | MUST | S-17 |
| SEC-03 | Every access to a private object (profile details, photos, matches, messages, reports, payments) is authorised, and IDs cannot be guessed. | MUST | S-17 |
| SEC-04 | If the product uses location, coarse location is worked out on the server, and coordinates or exact distances are never returned. Distances are shown in bands with added jitter, and changes of location are rate-limited. | MUST\* | S-17 |
| SEC-05 | For media, the file type is checked from its content, size is capped, files are re-encoded and metadata is stripped. Media is stored privately behind short-lived links, and access is revoked on block or deletion. | MUST | S-17 |
| SEC-06 | Against injection, output is encoded, rich text is sanitised, queries are parameterised, and the app uses CSRF protection, strict CORS and security headers, including a content security policy. | MUST | S-17 |
| SEC-07 | Sign-up, sign-in, codes, expressions of interest, messages, reports and uploads are all rate-limited. | MUST | S-17 |
| SEC-08 | Secrets are never committed. An example environment file is provided, the history is scanned, and any exposed secret is rotated. | MUST | S-36; IR-16 |
| SEC-09 | Every role has only the permissions it needs. Demo personas, including any demo moderator, cannot change the credentials of shared personas or run bulk destructive actions. The owner's super-admin login is never shared. | MUST | S-17, S-32 |
| SEC-10 | Moderators can see private messages only through a report, only the reported part, and every access is logged. | MUST | S-17 |
| SEC-11 | Dependencies are managed with a lockfile and a vulnerability scan, and every package suggested by AI is checked to exist and be reputable. | SHOULD | S-29, S-41 |
| SEC-12 | To resist scraping, discovery requires sign-in, page sizes are capped, there is no bulk export, and unusual activity triggers alerts. | SHOULD | S-17 |
| SEC-13 | Logs never contain passwords, codes, tokens, message bodies or precise locations. | MUST | S-17 |
| SEC-14 | Leaks and screenshots are discouraged by means that suit the web, such as blurring until a match or watermarking images with the viewer's handle ⚠️. | SHOULD | S-17, S-30 |
| SEC-15 | Payments use hosted checkout, so card data never touches the product's servers. Callback signatures are verified, and the amount and plan are checked on the server. | MUST | S-16, S-17 |
| SEC-16 | Sessions are rotated on sign-in, time out when idle, and can all be revoked at once. | SHOULD | S-17 |
| SEC-17 | The server never fetches URLs supplied by members unless they are on an allow-list. | MUST | S-17 |
| SEC-18 | A self-review against the OWASP Top 10 is done before submission. | SHOULD | G-04, S-38 |
| SEC-19 | An incident runbook covers containing and assessing an incident and notifying people as LR-05 requires. | MUST | S-17; LR-05 |

---

## 10. Data requirements

### 10.1 Data inventory (proposed; the retention periods need HD-09)

v0.3 adds the last column, which says whether each item applies to the D2-lite submission (the synthetic public demo) and to a launch. Rows that no longer apply stay, marked "not collected", so the trace remains intact.

| Data | Purpose | Visible to | Proposed retention | Applies in v0.3 (D2-lite) |
|---|---|---|---|---|
| Email address (and phone number, if ever used) | Account, security and transactional notices | The member only | For the life of the account, plus a minimal record for 1 year after deletion | Launch only. The public demo collects none |
| Credentials (hashed) and authentication factors | Sign-in | No one | For the life of the account | Demo: published synthetic demo logins only. Launch: members' own |
| Date of birth or derived age | Eligibility, and age display if chosen | The age band, to confirmed tablemates and matches | For the life of the account | Synthetic in the demo; launch |
| Profile content (first name, the one chosen line) | Table preview | Confirmed tablemates from the reveal to window close; matches | Until deletion, then purged within 30 days | Synthetic in the demo; launch |
| Photos | Matching | — | — | **Not collected** (PD-07) |
| Gender, orientation and who they seek; age range | Seating | Never shown to other members | Until deletion | Synthetic in the demo; launch. Kept private |
| Coarse location | Proximity | — | — | **Not collected** as device location. Members choose an area cluster, which is never shown to non-tablemates (PD-12) |
| Interest actions (picks) | Mutual reveal | Never shown in raw form, to anyone | **Deleted at window close**; only matches and aggregate counts are kept (v0.2: a rolling 180 days) | Demo and launch |
| Seat requests, holds, bookings, credits and simulated payments | Seating and entitlements | The member; admins at launch | Demo: until the sandbox is deleted or expires. Launch: as tax law requires | Demo and launch |
| Attendance | Eligibility for picks; the no-show rule | The member; the host at launch | As bookings | Demo (simulated) and launch |
| Matches and messages | Communication | The two members, and moderators only for messages attached to a report | Until unmatch or deletion. Reported items are kept for the investigation | Demo and launch |
| Reports, moderation actions and evidence | Safety and legal | Moderators | At least 1 year ⚠️ | Demo (inside the sandbox) and launch |
| Verification artefacts | Proving cohort membership (eligibility, not identity, age or record) | The verification process only | Raw artefacts deleted after the check; the result is kept | Demo: a simulated, labelled badge only. Launch: a consented cohort token |
| Payment records (no card data) | Billing and tax | The member and admins | As long as tax law requires ⚠️ | Demo: simulated rows only, with no card or bank fields. Launch |
| Consent records | Proof of consent | Admins | For the life of the account, plus the limitation period ⚠️ | Launch only |
| Security and access logs | Security and legal | Admins | At least 1 year (DPDP Rules 6 and 8(3)), and 180 days kept in India at launch (CERT-In) | Demo: the host's technical logs, disclosed in the privacy notice. Launch |
| Product analytics | Improving the product | Aggregated only | Pseudonymised and kept 13 months ⚠️ | Launch only. Synthetic events never count |
| Employer, college, diet | — | — | — | **Not collected** (v0.3: the employer avoid-list and diet field are removed) |
| Demo sandbox | Isolating each evaluator's synthetic world | The evaluator who opened it | Deleted on "delete this sandbox", or after 7 days without use ⚠️ | Demo only |
| Data linked to eLitmus | None in the demo | Not applicable | At launch, only with explicit consent (LR-13) | Launch only |

### 10.2 Requirements

| ID | Requirement | Pri | Trace |
|---|---|---|---|
| DR-01 | The inventory in §10.1 is kept up to date, and every field collected is mapped to a purpose and a retention period. | MUST | S-17 |
| DR-02 | Only the minimum the thesis needs is collected, and every field is justified. | MUST | S-17 |
| DR-03 | Sensitive data (photos, orientation, location, messages, verification artefacts, payments) is classified, and the controls in §9 are applied to it. | MUST | S-17 |
| DR-04 | The retention schedule is applied by automated purge jobs ⚠️ HD-09. | MUST | S-17; LR-06 |
| DR-05 | Dating data is kept apart from any eLitmus hiring system and its corporate customers, with separate storage, identifiers and analytics. | MUST | S-03, S-09, S-17; IR-19 |
| DR-06 | Seed data is fully synthetic, reproducible by script, varied and labelled, and contains no real person's data or likeness. | MUST | S-17, S-31; IR-27 |
| DR-07 | Analytics are first-party and pseudonymised, with no third-party advertising trackers. | SHOULD | S-17 |
| DR-08 | No government ID numbers, such as Aadhaar, are collected in this submission. | MUST | S-17, S-44 |
| DR-09 | Data is backed up, and restoring it works (NFR-AVL-04). | SHOULD | S-35 |

---

## 11. Architecturally significant requirements and open design decisions

### 11.1 Architecturally significant requirements

| ID | Requirement | Driven by | Implication (no technology named) |
|---|---|---|---|
| ASR-01 | The demo is always ready when an evaluator arrives. | NFR-AVL-01, NFR-AVL-03, NFR-AVL-05, FS-01, FS-02 | Hosting either never sleeps or serves a static shell instantly while the rest wakes up, and storage lasts the whole availability window. |
| ASR-02 | Both sides of a conversation see changes promptly. | FR-MSG-04, AC-03 | A channel that pushes updates from server to client, with an automatic fallback to polling. |
| ASR-03 | The visibility rules hold everywhere. | FR-MAT-02, FR-SAF-01, NFR-INT-02 | One policy layer applied by every query that returns members, rather than filters scattered across screens. |
| ASR-04 | Moderation meets the legal deadlines with one person on call. | LR-07, FR-SAF-03, FR-SAF-04 | Automatic hiding based on severity, plus deadline countdowns and alerts. |
| ASR-05 | Media and location stay private. | SEC-04, SEC-05 | Coarse location worked out on the server, and media kept in private storage behind short-lived links. |
| ASR-06 | Payments are never granted twice or lost. | FR-MON-07, SEC-15 | A payment state machine driven by verified callbacks, with idempotency keys. |
| ASR-07 | The demo can be reset, and time can be shifted for demo personas. | FR-DEM-05, FR-DEM-06 | Demo data is marked and can be separated out, with tooling for resetting and shifting time. |
| ASR-08 | The app costs nothing and has hard ceilings. | NFR-CST-01, NFR-CST-02, CON-02 | Few external services, a design that respects quotas, and kill switches. |
| ASR-09 | There is a credible path to more than a million users. | NFR-SCL-01, NFR-SCL-02 | Stateless request handling, discovery that is indexed, paginated and can be partitioned by region or community, and background jobs for heavy work. |
| ASR-10 | Every part can be explained in an interview. | IR-15, ER-20 | Conventional, well-understood patterns are preferred over novel ones, backed by decision records. |
| ASR-11 | Dating and hiring contexts never mix. | DR-05, LR-13, IR-19 | Identity and data boundaries are kept separate from every eLitmus system. |
| ASR-12 | Compliance leaves a trail of evidence. | LR-02, LR-03, LR-06, FR-ADM-03 | A consent ledger, a deletion pipeline and an audit log. |

### 11.2 Open design decisions (taken after HD-01; technologies are named only then)

| ID | Decision | Options to compare | Driven by |
|---|---|---|---|
| DD-01 | Rendering model | Server-rendered pages, a single-page app with an API, or a hybrid | NFR-PERF-01, NFR-AVL-03, ASR-10 |
| DD-02 | How live updates are delivered, and the fallback | A persistent connection, server-sent events or polling | ASR-02 |
| DD-03 | Main data store and query model | Relational or document, with or without geo support | ASR-03, ASR-09, NFR-INT-01 |
| DD-04 | Media storage and image processing | Object storage with signed links, processing at upload time or on demand | ASR-05, NFR-PERF-04 |
| DD-05 | Sign-in method | Password, an email link or code, or passkeys | FR-ACC-01, FR-ACC-03, SEC-02, CON-10 |
| DD-06 | Hosting layout and region | One service, or a separate front end and API; choice of region | ASR-01, ASR-08, LR-18 |
| DD-07 | Email delivery | Providers' free tiers, quotas and deliverability | FR-ACC-01, FS-03 |
| DD-08 | Payment sandbox | Gateways with an Indian test mode | FR-MON-03, LR-11 |
| DD-09 | Moderation tooling | A manual queue, plus free automated image screening | FR-SAF-03, FR-SAF-04, HD-15 |
| DD-10 | Analytics | Events built in-house, or a privacy-preserving tool | NFR-OBS-03, DR-07 |
| DD-11 | AI provider and data flow (only if HD-14 adopts AI) | Hosted model APIs, or models running on the device or self-hosted | FR-AI-02, FR-AI-04, FR-AI-06 |
| DD-12 | Demo reset and time shifting | Re-seeding scripts, restoring a snapshot, or a clock offset per persona | ASR-07 |

---

## 12. Constraints and granted freedoms

### 12.1 Constraints

| ID | Constraint | Source | Consequence |
|---|---|---|---|
| CON-01 | The product runs in the browser, as a web app or PWA. | S-30, S-35 | No app-store distribution, and features that exist only in native apps are unavailable (CON-11). |
| CON-02 | You are not expected to spend money, and free tools, services and hosting are acceptable (S-44). Planning constraint: no paid service without the owner's explicit approval. (v0.3 E0 correction. v0.2 read: "You are expected not to spend money.", which hardened an expectation into a prohibition.) | S-44 | Free tiers by default. Expect services that sleep, quotas, and free databases that expire. No paid SMS, ID verification or AI APIs unless the owner approves. |
| CON-03 | The submission deadline is 7 Dec 2026, the interview is on 15 Dec 2026, and today is 29 Nov 2026. The brief and the form give no deadline; the owner confirmed 7 Dec on 29 Nov 2026 (v0.1 read: "no submission deadline is given"). | G-05, F-11; owner, 29 Nov 2026 | There are 8 days to build, test and submit, so the MVP must be scoped ruthlessly. |
| CON-04 | The work is done solo and must be original. | S-39, S-40, S-43 | The scope must fit one person, and you make the key decisions. |
| CON-05 | The complete source goes on GitHub. | S-36 | Everything needed to run it is in the repo, except secrets. |
| CON-06 | There is no access to eLitmus data or systems (assumed). | S-09, S-11; ASM-02 | Any integration can only be simulated. |
| CON-07 | Third-party components must be disclosed. | S-42 | An inventory is kept (NFR-MNT-04). |
| CON-08 | Indian jurisdiction applies (assumed). | S-17; ASM-03 | §8 applies. |
| CON-09 | No real payments. | The public demo uses a clearly labelled simulated checkout with no card or bank fields. A provider sandbox only if probe E6 passes (LR-11). | Sandbox only (LR-11). |
| CON-10 | SMS one-time codes cost money, and in India the sender must register on DLT. | S-17, S-44 | The demo signs people in by email or passwordless methods. |
| CON-11 | The web platform has limits: screenshots can't be blocked, push on iOS works only for installed web apps, and background work is limited. | S-30 | Design around them (SEC-14, FR-NOT-03). |
| CON-12 | The form takes only full links, has no credentials field and warns against sharing passwords. | Published synthetic demo logins plus one-click entry, each opening an isolated sandbox (ER-11, FR-DEM-07). | One-click demo access (FR-DEM-07). |
| CON-13 | The product is exposed to the public internet. | S-35 | Strangers and bots will turn up (IR-29, FS-10). |
| CON-14 | The interview examines the code and the reasoning. | S-38, G-06 | Everything must be explainable (IR-15). |

### 12.2 Granted freedoms

| ID | Freedom | Source | How to use it |
|---|---|---|---|
| FRE-01 | Any technology stack, language, framework, database, platform or tools. | S-28 | Pick what you can explain and ship fastest (ASR-10). |
| FRE-02 | Any AI for generating code. | S-29 | Use it, but review and understand everything it produces (IR-15, SEC-11). |
| FRE-03 | Public resources, documentation, libraries and tools. | S-41 | Prefer well-maintained libraries, and record them (NFR-MNT-04). |
| FRE-04 | Templates, open-source projects and third-party components, as long as they are disclosed. | S-42 | Disclose each one with its licence (ER-16). |
| FRE-05 | Free tools, services and hosting. | S-44 | Check each one's limits against the availability window (NFR-AVL-05). |
| FRE-06 | No predefined solution and no fixed feature checklist. | S-25, S-27 | Build a few things deeply rather than many things thinly, and say why (IR-11). |

---

## 13. Assumptions

| ID | Assumption | Basis | If wrong | Approval |
|---|---|---|---|---|
| ASM-01 | Resolved in v0.2: the submission deadline is 7 Dec 2026, so submit as early as quality allows (v0.1 assumed only that it falls before 15 Dec). | Owner, 29 Nov 2026; G-05 gives only the interview date | A late submission is excluded | Resolved (Q-01 answered) |
| ASM-02 | The product stands alone, with no real eLitmus data or systems. Any integration is simulated and labelled. | S-09, S-11 (nothing was provided) | A missed chance to integrate | ⚠️ Yes |
| ASM-03 | The market is India, prices are in INR and the interface starts in English. | eLitmus is Indian, and the brief compares the pH Test to CAT, GATE and JEE (S-06) | Rework on legal and pricing | ⚠️ Yes |
| ASM-04 | The target pool is the 2020–23 graduating batches: about 24–29 years old in late 2026, mostly engineering or IT graduates, early in their careers and living in metro hubs. | S-05, S-11 | The wrong segment is targeted | ⚠️ Check (Q-04) |
| ASM-05 | The pool probably has far more men than women. | S-05: an assessment for IT jobs drawn mainly from engineering graduates | The supply-side problem is underestimated | ⚠️ Check (Q-04). This one is critical |
| ASM-06 | Payments run only in sandbox mode. | S-44, CON-09 | Not applicable | ⚠️ Yes (HD-08) |
| ASM-07 | Seed data is synthetic and labelled, with no real people. | S-17, S-31 | Legal and ethical exposure | ⚠️ Yes (HD-10) |
| ASM-08 | Several evaluators will use mixed devices and shared credentials, and spend about 10–20 minutes each. | S-32 ("some user ids"), G-04 | The demo is the wrong size for how it's used | ⚠️ Ask (Q-06) |
| ASM-09 | The app has to stay live until at least 22 Dec 2026. | G-05 | A broken link at the interview | ⚠️ Yes (HD-13) |
| ASM-10 | No native apps. | S-30 | Not applicable | ⚠️ Yes |
| ASM-11 | The product has its own consumer brand, optionally "by eLitmus". | S-03; IR-25 | The brands clash | ⚠️ Ask (Q-03), HD-03 |
| ASM-12 | The repo will be public, or shared with the evaluators. | S-36 | Evaluators can't open the link | HD-12 |
| ASM-13 | Handling "legal implications" means designing for compliance, demonstrating the core controls and documenting the rest. | S-17 | Building too little or too much | ⚠️ Yes |
| ASM-14 | All genders and orientations are supported. | S-14, S-17 | Some users are excluded | ⚠️ HD-06 |
| ASM-15 | Using AI help for code and documents is acceptable if it is disclosed and fully understood. | S-29, S-39, S-40; the F-10 example mentions using agents | An integrity concern | ⚠️ HD-19 |
| ASM-16 | Strangers will find the public URL. | S-35 | Unmoderated content appears | Not needed |
| ASM-17 | In a real launch, eLitmus would be the operator (the data fiduciary and the intermediary), and you act as founder and PM. | S-14, S-17 | The wrong legal entity appears on the legal pages | ⚠️ HD-20 |

---

## 14. Ambiguities and interpretations

| ID | Ambiguity | Source | Readings | Recommended reading | Approval |
|---|---|---|---|---|---|
| AMB-01 | No submission deadline is given. | G-05, F-11 | Some time before 15 Dec, or some other date | Resolved in v0.2: 7 Dec 2026, confirmed by the owner on 29 Nov 2026 | Resolved (Q-01 answered) |
| AMB-02 | Where should the credentials go? The brief says the form will take user IDs and passwords, but the live form has no such field and warns against passwords. | S-32, F-11 | Put them in an answer field; build in-app demo access and list them in the README; or email them separately | Build in-app demo access and list them in the README, and say in one answer that the demo logins are on the login page | ⚠️ HD-11 **Resolved by E0 (30 Nov 2026):** the form indeed has no credentials field. Publish synthetic demo logins that open an isolated sandbox each (ER-11), and mention them in the hosting-link answer. |
| AMB-03 | How "working" does the product have to be? | S-31 | Anything from a clickable mock-up to production-ready | Deployed, with real persistence, multiple users, real authentication and complete flows. Only external dependencies are simulated, and each simulation is labelled | ⚠️ Yes |
| AMB-04 | How different from Tinder and Hinge is different enough? | S-02, S-19, S-24 | Any new feature, or a different core loop and value proposition | A different core loop and value proposition. It must also differ from the incumbents' recent India features (vetted waitlist, screenshot blocking, verification) | ⚠️ Yes |
| AMB-05 | Do the legal implications need to be built, or only documented? | S-17 | Documented, built, or both | Both, split as in §8 between the demo and a launch | ⚠️ Yes |
| AMB-06 | Is a native app allowed? | S-30 ("may") | Web or PWA only, or native allowed too | Web or PWA only | ⚠️ Yes |
| AMB-07 | Do payments have to actually work? | S-16, S-31, F-08 | Only described in writing, a visible paywall, or a sandbox purchase | A visible paywall plus a sandbox purchase | ⚠️ HD-08 |
| AMB-08 | Can the eLitmus user base be counted on as a channel? | S-09, S-11 | Unconditionally, or only subject to consent | Only subject to consent | ⚠️ HD-17 |
| AMB-09 | Should the repo be public? | S-36, S-38 | Public or private | Public, unless eLitmus says otherwise | HD-12 |
| AMB-10 | Can AI be used for more than code? | S-29, S-39, S-40 | The brief doesn't say | Allowed with disclosure, as long as you own the decisions | ⚠️ HD-19 |
| AMB-11 | What does "2020 to 2023 batches" mean? | S-11 | Graduation years, or the years they took the test | Graduation years | Q-04 |
| AMB-12 | Does "over a million users" mean registered, active or reachable users? | S-11 | Any of the three | Treat the reachable share as unknown and model it conservatively | Q-04 |
| AMB-13 | Will scale be tested or only argued? | F-07 | Either | Argued through a credible design. A small load test is optional | Not needed |
| AMB-14 | Should the journey log be real or idealised? | F-10 | Either | Real, dated, with hours, and backed by commits | Not needed |
| AMB-15 | The form gives Heroku and Netlify as hosting examples. Are they required? | F-05 | Required, or just examples | Just examples. Heroku has had no free plan since November 2022, which conflicts with S-44 | Not needed |
| AMB-16 | What does "dating" cover: casual, serious or friendship? | S-13, S-14 | Any of these | This is a product decision. Keep in mind that the 2026 Bill targets casual dating | ⚠️ HD-02 |
| AMB-17 | Who is the operator named on the legal pages? | S-14, S-17 | You or eLitmus | "Demo operated by the candidate for an eLitmus assignment" | ⚠️ HD-20 |
| AMB-18 | Will evaluators sign up themselves? | S-32, S-35 | Yes or no | Support both demo personas and fresh sign-ups | Not needed |

---

## 15. Edge cases

### 15.1 Onboarding and identity

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-01 | Someone enters a date of birth under 18. | Refuse them. Store nothing except a short-lived key for rate limiting, and show "You must be 18 or older". | FR-ELG-01, LR-17 |
| EC-02 | A member lied about their age and is later reported as a minor. | Hide the account automatically on the report, have a moderator review it, and suspend and purge it if confirmed. | FR-SAF-03, LR-17 |
| EC-03 | The same email arrives with different capitalisation or plus-addressing. | Normalise it and apply the policy. | FR-ACC-04 |
| EC-04 | The verification email lands in spam or never arrives. | Allow a resend after a cooldown. Demo personas are not affected. | FR-ACC-01, FS-03 |
| EC-05 | An evaluator leaves onboarding halfway through. | Keep a draft and resume at the next sign-in. | NFR-USE-03 |
| EC-06 | Names or bios contain emoji, Indic scripts, very long text, zero-width or right-to-left characters, or HTML. | Store and display them safely, enforce length limits and keep the layout intact. | SEC-06, NFR-USE-04 |
| EC-07 | Someone uploads an iPhone HEIC photo, a huge file, an animated image, or a non-image renamed to .jpg. | Convert it or reject it with a clear message. | FR-PRO-02, SEC-05 |
| EC-08 | A banned member registers again. | Refuse them based on the normalised identifier. | FR-SAF-07 |

### 15.2 Discovery and matching

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-09 | There are no candidates for a city or set of preferences. | Show an honest empty state with a next step. | FR-MAT-06 |
| EC-10 | Two members express interest in each other at the same moment. | Create one match and one conversation. | FR-MAT-04, NFR-INT-01 |
| EC-11 | A member changes their gender, orientation or preferences. | Recompute discovery, keep existing matches and tell the member. | FR-PRO-03 |
| EC-12 | A member pauses while conversations are open. | Hide them from discovery, but existing matches can keep talking ⚠️ confirm. | FR-ACC-06 |
| EC-13 | Inactive members clutter discovery. | Fade them out based on inactivity. | FR-MAT-07 |
| EC-14 | One profile gets most of the attention, for example because of gender skew. | Balance exposure, and add caps if the thesis needs them. | FR-MAT-07, ASM-05 |
| EC-15 | A member travels or moves city. | Update the coarse location, subject to a rate limit. | SEC-04 |

### 15.3 Messaging

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-16 | A member is blocked while the other person is typing. | The send fails gracefully, and the conversation disappears for both. | FR-SAF-01, NFR-INT-02 |
| EC-17 | A member unmatches mid-conversation. | Both lose access. Anything reported is kept. | FR-MAT-05 |
| EC-18 | The network drops while a message is sending. | Retry without creating duplicates. | FR-MSG-02 |
| EC-19 | A phone number, payment ID or link is shared early. | Optionally show a safety tip. | FR-MSG-06 |
| EC-20 | Someone sends an unsolicited explicit image. | Blur or block it by default, and offer a way to report it. | FR-MSG-05, FR-SAF-03 |
| EC-21 | An office network blocks the live channel. | Fall back to periodic refresh. | FR-MSG-04, FS-07 |

### 15.4 Safety and moderation

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-22 | An intimate-image report comes in at 3 a.m. | Hide the content immediately, put it at the top of the queue and start the deadline countdown. | FR-SAF-03 |
| EC-23 | Someone files false reports or mass-reports a member. | Weigh reporters by reputation, rate-limit reports and restore content when a report is dismissed. | FR-SAF-04, SEC-07 |
| EC-24 | A reported member deletes their account to escape moderation. | Keep the evidence and a minimal record. | LR-06 |
| EC-25 | Someone impersonates a public figure or a colleague. | Offer it as a report category, use verification and take the profile down. | FR-SAF-02, FR-SAF-05 |
| EC-26 | A member wants to avoid colleagues or recruiters. | Offer controls to hide from them, if verification uses work email domains. | FR-PRO-04, DR-05 |

### 15.5 Payments

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-27 | A payment succeeds but the callback is late or lost. | Mark it pending, reconcile it, and grant the entitlement once it is verified. | FR-MON-07 |
| EC-28 | A callback is replayed. | Grant nothing a second time. | FR-MON-07 |
| EC-29 | A member cancels partway through a billing cycle. | Keep access until the end of the period, with no further charge. | FR-MON-05 |
| EC-30 | A subscription lapses. | Premium features switch off, and no data is lost. | FR-MON-02 |
| EC-31 | A member asks for a refund. | Show the policy and handle it through admin. | FR-MON-04 |
| EC-32 | A member deletes their account with an active subscription. | Warn them, and cancel the renewal. | FR-PRV-03, FR-MON-05 |

### 15.6 Data and account lifecycle

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-33 | A deleted member still shows up in other people's conversation lists. | Show them as "member left", and remove their content according to the policy. | FR-PRV-03, NFR-INT-02 |
| EC-34 | A member withdraws consent for an optional use of their data. | Stop that processing, and let the feature degrade. | FR-ELG-04 |
| EC-35 | The notice or terms get a new version. | Ask members to accept again. | FR-ELG-06 |

### 15.7 Evaluation and demo

| ID | Scenario | Expected behaviour | Requirement |
|---|---|---|---|
| EC-36 | Two evaluators use the same persona at once. | Nothing crashes. Their actions may interleave, and personas are reset on a schedule. | FR-DEM-05, ASM-08 |
| EC-37 | An evaluator tries to change a demo persona's password or delete it. | Shared personas block this. | SEC-09 |
| EC-38 | A time-based feature would normally mean waiting. | Use the demo fast-forward. | FR-DEM-06 |
| EC-39 | An evaluator signs up with their real email and uploads a real photo. | Treat it as real personal data: show the notice, allow deletion and purge it after evaluation ⚠️. | FR-DEM-09, IR-29 |
| EC-40 | An evaluator opens the app on a desktop first and a phone later. | Keep the same session or make re-login simple, with a responsive layout. | NFR-USE-02 |
| EC-41 | An evaluator tests with security payloads. | Handle them safely and never show a stack trace. | SEC-06, NFR-USE-03 |

---

## 16. Failure scenarios

| ID | Failure | Effect | Likelihood | Detection | Mitigation |
|---|---|---|---|---|---|
| FS-01 | An idle host takes 30–60 seconds or more to wake on the first visit. | The evaluator thinks the app is broken. | High | Timings from the uptime monitor | NFR-AVL-03, ASR-01 |
| FS-02 | A free database expires, sleeps or fills up during the availability window. | An outage or lost data. | Medium | The dependency register and alerts | NFR-AVL-05, NFR-AVL-04 |
| FS-03 | The email quota runs out or mail goes to spam. | New sign-ups are blocked. | Medium | Delivery logs | FR-DEM-07, EC-04 |
| FS-04 | The demo state is vandalised or drifts. | A broken first impression. | High | A persona health check | FR-DEM-05, SEC-09 |
| FS-05 | A late deploy breaks production. | An outage during evaluation. | Medium | The smoke test | NFR-AVL-06, NFR-QA-02 |
| FS-06 | A secret leaks in the public repo. | Abuse and cost. | Medium | A secret scan | SEC-08 |
| FS-07 | The live channel is blocked. | Messages appear late. | Medium | Client telemetry | FR-MSG-04 |
| FS-08 | The payment sandbox is down or slow. | The purchase demo fails. | Low to medium | A health check | FR-MON-07. Keep a recorded walkthrough as a backup |
| FS-09 | The AI quota runs out or the service goes down (if AI is used). | The feature errors. | Medium | Error alerts | FR-AI-04 |
| FS-10 | Bots sign up and spam. | Junk content and burned quota. | Medium | An alert on unusual sign-ups | FR-ACC-05, FR-ADM-02 |
| FS-11 | A stranger uploads explicit or illegal content. | Evaluators see it, and there is legal exposure. | Low to medium | Reports and screening | FR-SAF-03, HD-15 |
| FS-12 | Something doesn't work in iOS Safari. | The core flow breaks on iPhone. | Medium | A cross-browser smoke test | NFR-CMP-01 |
| FS-13 | A time-zone bug affects time-based logic. | The wrong state is shown. | Medium | Tests | NFR-INT-03 |
| FS-14 | A race condition creates duplicate matches. | A confusing state. | Medium | Tests | FR-MAT-04 |
| FS-15 | A third-party asset or CDN is blocked. | The layout breaks. | Low | The smoke test | Self-host critical assets (NFR-AVL-05) |
| FS-16 | The README steps fail on a clean machine. | The code makes a poor impression in evaluation. | Medium | A test from a fresh clone | NFR-MNT-01 |
| FS-17 | You can't explain code that AI generated. | You lose credibility in the interview. | Medium | Rehearsing a walkthrough | IR-15, NFR-MNT-05 |
| FS-18 | Image storage or bandwidth limits are exceeded. | Images break. | Medium | Usage alerts | NFR-PERF-04, NFR-CST-02 |
| FS-19 | At launch, a moderation deadline is missed. | The legal "safe harbour" protection is lost. | Medium | Deadline alerts | FR-SAF-03, LR-07 |
| FS-20 | Personal data is breached. | Notices required by law, and lost trust. | Low | Monitoring | SEC-19, LR-05 |

---

## 17. Acceptance criteria and definition of done

### 17.1 Acceptance scenarios

| ID | Scenario (Given / When / Then) | Verifies |
|---|---|---|
| AC-01 | **Given** a device on a network other than yours, in a private window, **when** the full submitted URL is opened after at least 30 minutes with no traffic, **then** the landing page appears over HTTPS within 3 seconds and the app becomes interactive within 60 seconds, showing a waking-up state if needed. | ER-10, NFR-AVL-01, NFR-AVL-03 |
| AC-02 | **Given** the sign-in page, **when** an evaluator picks a demo persona, **then** they are signed in without typing anything and land on that persona's populated state. | ER-11, FR-DEM-07 |
| AC-03 | **Given** personas A and B, already matched and open in two browsers, **when** A sends a message, **then** B sees it exactly once, within 2 seconds or on the next refresh if live updates are unavailable. | FR-DEM-02, FR-MSG-04 |
| AC-04 | **Given** an unused email address, **when** an evaluator signs up and completes onboarding with any supported gender and preference, **then** they see at least 10 candidates and reach the core experience within 7 minutes. | FR-ACC-01, FR-DEM-03, NFR-USE-01 |
| AC-05 | **Given** a date of birth one day short of 18 years, **when** it is submitted, **then** sign-up is refused and no profile or photo is stored. **Given** exactly 18 years, sign-up continues. | FR-ELG-01 |
| AC-06 | **Given** onboarding, **when** the member reaches data collection, **then** the notice and terms are shown first, optional consents are off by default, each consent is recorded with its version and time, and withdrawing one takes no more steps than granting it. | FR-ELG-02, FR-ELG-03, FR-ELG-04 |
| AC-07 | **Given** A has expressed interest in B but B has not responded, **when** A tries to message B through the interface or the API, **then** the message is refused. | FR-MAT-03 |
| AC-08 | **Given** A and B are matched, **when** A blocks B, **then** within 1 minute neither appears in the other's discovery, the conversation is gone for both and B's API calls to message A fail. Nothing beyond the conversation disappearing tells B that A blocked them. | FR-SAF-01, FR-MAT-02 |
| AC-09 | **Given** a photo of B's, **when** A reports it as intimate imagery, **then** within 1 minute it is hidden from everyone except moderators and sits at the top of the queue with a 2-hour countdown. | FR-SAF-03, FR-SAF-04 |
| AC-10 | **Given** a free member who has reached a premium limit, **when** they open the upgrade screen, **then** they see the price in INR including taxes, the billing period, the renewal terms, how to cancel and the refund policy before paying. After a sandbox payment, the entitlement appears only once the server has verified the payment, and cancelling takes no more steps than buying. | FR-MON-02, FR-MON-03, FR-MON-04, FR-MON-05 |
| AC-11 | **Given** a member, **when** they delete their account, **then** they are signed out, disappear from discovery and matches within 1 minute, and see what is kept, why and for how long. Purge jobs then remove content on schedule. | FR-PRV-03 |
| AC-12 | **Given** 3 people who know both Tinder and Hinge, **when** each uses a demo persona for 3 minutes, **then** each can say in one sentence how the core experience differs from both apps, and what they say matches the thesis. | ER-05, ER-07, FR-MAT-01 |
| AC-13 | **Given** a clean machine with only the listed prerequisites, **when** someone follows the README, **then** the app is running with seed data within 15 minutes, a secret scan of the full history comes back clean and the third-party disclosure exists. | ER-12, ER-13, NFR-MNT-01, NFR-MNT-02, NFR-MNT-04 |
| AC-14 | **Given** the completed form, **when** it is reviewed before submitting, **then** all 10 required fields are filled, both links are complete (not shortened) and open in a private window, and the answers name real features of the deployed app. | ER-14 |
| AC-15 | **Given** any API response that includes other members, **when** it is inspected by an automated test, **then** it contains no coordinates and no distances outside the bands. | SEC-04, FR-MAT-08 |
| AC-16 | **Given** every endpoint for a private resource, **when** a different member requests it in an automated test, **then** the request is refused. | SEC-03 |
| AC-17 | **Given** the reset or delete control in a sandbox, **when** it runs, **then** that sandbox, and only that sandbox, is back in its standard state (reset) or gone (delete) within 1 minute. Sandboxes unused for 7 days are deleted ⚠️. (v0.3 proposal, RV-38. v0.2 read: every persona reset within 30 minutes by a daily scheduled reset.) | FR-DEM-05, NFR-AVL-04 |
| AC-18 | **Given** the app has been submitted, **when** production is deployed, **then** the deploy comes from a tagged release and is followed by a smoke check that is logged. | NFR-AVL-06, NFR-QA-02 |

### 17.2 Definition of done for the submission

- [ ] Product thesis approved (HD-01) and stated on the landing page (FR-GRO-01)
- [ ] Every MUST requirement in classes A and B met; class D and N/A rows are outside the submission with a stated reason (Appendix G); any waiver recorded in the decision log
- [ ] AC-01 to AC-18 pass on production
- [ ] Demo personas working and the evaluator guide ready (FR-DEM-01, FR-DEM-10)
- [ ] Legal pages in place: privacy notice, terms, community guidelines, grievance page, refund policy and safety centre (LR-02, LR-07, LR-10, FR-SAF-06)
- [ ] README covers the overview, how to run it, the architecture, demo access, and disclosure of third-party components and AI use (ER-13, ER-16, IR-30)
- [ ] Decision log and journey log complete (IR-11, IR-12)
- [ ] Form answers drafted against §17.3 and proofread
- [ ] eLitmus Candidate ID and registered email to hand (F-02, F-03)
- [ ] Release tagged and production frozen (NFR-AVL-06)
- [ ] Uptime monitor running until 22 Dec (NFR-AVL-01)

### 17.3 Form answer readiness

| Form question | Must contain | Evidence |
|---|---|---|
| Q7: Go-to-market and scaling (F-07) | The launch segment and the first community or city; channels, including consented eLitmus outreach; the plan for getting enough people in one place; growth loops; metrics; the product roadmap; the path to scale and the capacity assumptions; the regulatory watchlist | IR-08, IR-20, IR-24, NFR-SCL-01, LR-19 |
| Q8: Monetisation (F-08) | Why most people won't pay; what stays free; what is paid and why it's worth it; price points and affordability; revenue that doesn't come from members; your stance on dark patterns; unit economics | IR-07, IR-21, FR-MON-01, FR-MON-02, FR-MON-10, NFR-CST-03 |
| Q9: Hypothesis and assumptions (F-09) | The target segment; the problem and the evidence for it; USPs against the incumbents, including their recent India changes; falsifiable hypotheses with metrics; the key assumptions and how you'll check them | IR-22, IR-23, FR-DIFF-02, ASM-04, ASM-05 |
| Q10: Journey (F-10) | Dated days, hours, what was done, decisions, AI use, deployment and smoke tests | IR-12, IR-30 |
| Q5 and Q6: Links (F-05, F-06) | Complete URLs | ER-10, ER-12 |

---

## 18. Out of scope

| ID | Out of scope | Reason | Revisit when | Trace |
|---|---|---|---|---|
| OOS-01 | Native iOS and Android apps | CON-01, ASM-10 | eLitmus asks for them | S-30 |
| OOS-02 | Real payment processing and merchant onboarding | CON-09 | Launch | S-44 |
| OOS-03 | Real eLitmus data or single sign-on with eLitmus | ASM-02 | eLitmus approves it and users consent | S-09 |
| OOS-04 | Government ID or Aadhaar checks, and paid biometric verification | Cost and legal risk (DR-08) | Launch, after a legal review | S-17, S-44 |
| OOS-05 | SMS one-time codes | CON-10 | Launch | S-44 |
| OOS-06 | Voice and video calls, unless the thesis needs them | Cost and scope | HD-01 | S-44 |
| OOS-07 | End-to-end encrypted messaging | It conflicts with reviewing reported content, and it adds scope | A design review before launch | S-17 |
| OOS-08 | Round-the-clock human moderation | One person is doing this | Launch | S-17 |
| OOS-09 | Paid marketing, or acquiring real users before evaluation | Zero spend, and the demo uses demo data | Launch | S-44 |
| OOS-10 | Interface languages other than English | Time | Launch | S-11 |
| OOS-11 | Load testing at a scale of 1M | Cost and time | An optional small test | S-11 |
| OOS-12 | Setting up a legal entity, appointing a real grievance officer and making regulatory filings | It is a demo | Launch | S-17 |
| OOS-13 | Keeping demo logs within India | Free hosting regions | Launch (CERT-In) | S-17, S-44 |
| OOS-14 | Matrimony-specific features, such as family-managed profiles, unless the thesis needs them | Scope | HD-01, HD-02 | S-13 |

---

## 19. Decisions requiring human approval

HD-01 is yours to make under the brief's own rule (S-40). This document gives it structure (Appendix A), not an answer.

| ID | Decision | Options | Recommended default | Unblocks | Trace |
|---|---|---|---|---|---|
| HD-01 | The product thesis: the problem, the segment and the core mechanic that makes it different | Yours to define, using Appendix A | None, deliberately | FR-DIFF-01, FR-MAT-01, FR-GRO-03 | S-19, S-25, S-40 |
| HD-02 | What kind of relationships it is for | Casual, serious, both, or friendship-first | Decide with the 2026 Bill in mind | Copy, features, and the risks in F-07 | S-13, S-17 |
| HD-03 | Brand | Standalone, "by eLitmus", or fully eLitmus-branded | Standalone, optionally "by eLitmus", until eLitmus agrees | The landing page and legal pages | S-03, S-08 |
| HD-04 | How members prove they are real | Email only, a work or college email domain, a selfie check, or a simulated link to an eLitmus account | Email plus one check that keeps little data | FR-SAF-05 | S-17, S-24 |
| HD-05 | Sensitive attributes | Collect none, collect them optionally and keep them hidden, or collect them optionally and allow filtering | Optional and hidden, with no caste field | FR-PRO-05, NFR-ETH-02 | S-17 |
| HD-06 | Inclusivity | All genders and orientations, or binary only | The seating rule supports all genders and orientations through reciprocal preferences. The pilot promises mixed tables only, and opens opt-in same-gender tables when density allows (E1). No claim of full inclusion (proposed RV-36; AP-1). v0.2 recommended: "All genders and orientations". | FR-PRO-03, FR-DEM-03 | S-14, S-17 |
| HD-07 | Monetisation model | Subscription, pay per use, events, partnerships, ads, or a mix | Choose to suit the thesis, and avoid ads that need third-party trackers | FR-MON-02, FR-MON-10 | S-08, S-16, F-08 |
| HD-08 | How deep the payment demo goes | A paywall only, a sandbox purchase, or a simulated provider | A sandbox purchase in a real gateway's test mode | FR-MON-03 | S-16, S-31 |
| HD-09 | Retention schedule | As set out in §10.1 | As proposed in §8.3 | DR-04, LR-06 | S-17 |
| HD-10 | Seed imagery | Illustrations, AI-generated faces (labelled), or no photos | Illustrations, or labelled AI images | FR-DEM-04 | S-17 |
| HD-11 | How evaluators get their logins | One-click in the app plus the README, inside a form answer, or by email to the recruiter | Published synthetic demo logins on the landing page, in the README and beside the hosting link; each login opens an isolated sandbox (ER-11; AP-3). v0.2 recommended: "In the app and the README, and mentioned in a form answer". | FR-DEM-07 | S-32, F-11 |
| HD-12 | Repo visibility | Public, or private with access granted | Public | ER-12 | S-36 |
| HD-13 | How long the app stays live | Until 15 Dec, a week after that, or indefinitely | Until 22 Dec 2026, monitored, with a rehearsed restore (E4). This is a target, not a guarantee. | NFR-AVL-01 | S-35, G-05 |
| HD-14 | AI features in the product | None, assistive or central | Decide to suit the thesis. If there are any, FR-AI-01 to FR-AI-07 apply | FR-AI-01 | S-17, S-29 |
| HD-15 | Photo moderation | Review before publishing, review after publishing, or automated screening followed by review | Review before publishing for accounts that aren't demo accounts, during evaluation | FR-PRO-02, FS-11 | S-17 |
| HD-16 | Contact before both sides opt in | Never, as a paid feature, or as a limited introduction | Never, by default | FR-MAT-03 | S-17 |
| HD-17 | Use of eLitmus assessment data, such as pH Test results | Never, as an opt-in signal, or as a central feature | Never in the demo, and only with explicit opt-in if ever | LR-13, DR-05 | S-09, S-17 |
| HD-18 | Your target submission date | Any date up to the 7 Dec 2026 deadline (owner, 29 Nov 2026) | Set your own date with a buffer before 7 Dec (a 6 Dec target is proposed in REQUIREMENTS_REVISIONS.md) | The plan | G-05 |
| HD-19 | Disclosing AI help | None, a README note, or a detailed account | A README note listing where AI helped | ER-16, IR-30 | S-29, S-42 |
| HD-20 | Operator named on the legal pages | You, eLitmus, or a placeholder | "Demo operated by the candidate for an eLitmus assignment" | LR-02, LR-07 | S-14, S-17 |
| HD-21 | The proposed numeric targets in §6, §7, §10 and §17 | Approve them or change them | Approve them, or adjust as you see fit | NFR-AVL-03, NFR-USE-01, AC-04 | G-04 |

---

## 20. Open questions for eLitmus

No channel for questions is mentioned (G-05 says details will be shared separately). If there isn't one, the fallbacks apply.

| ID | Question | Why it matters | Fallback if unanswered | Trace |
|---|---|---|---|---|
| Q-01 | What is the submission deadline? | Only the interview date is given. | Answered by the owner on 29 Nov 2026: 7 Dec 2026. | G-05 |
| Q-02 | Where should demo credentials go, given the form has no field for them and warns against passwords? | The brief and the form contradict each other. Resolved by E0: published synthetic demo logins with a sandbox per login (ER-11). | One-click demo access in the app, plus the README. | S-32, F-11 |
| Q-03 | May the product use the eLitmus name or brand? | Brand risk, and what goes on the legal pages. | A standalone brand. | S-03 |
| Q-04 | Can you share anonymised figures on the 2020–23 users: gender mix, cities, employment and how many can be reached by email? | They shape the segment and the plan for getting enough people in one place. | State ASM-04 and ASM-05 as assumptions. | S-11 |
| Q-05 | Should the repo be public? | Whether evaluators can get in. | Public. | S-36 |
| Q-06 | How many evaluators will there be, on which devices, and should each get separate logins? | A new sandbox per login, so the number of evaluators does not matter (E2). v0.2: "Several sets of personas." | Several sets of personas. | S-32 |
| Q-07 | How long must the app stay live? | It shapes the hosting plan. | Until 22 Dec 2026. | S-35 |
| Q-08 | Do you expect AI use beyond code to be disclosed? | Integrity. | Disclose it in the README. | S-29 |
| Q-09 | Is any spending reimbursed, or is it strictly zero? | The choice of tools. | Strictly zero. | S-44 |
| Q-10 | Should the legal pages name eLitmus as the operator? | What goes on the legal pages. | Name you as the operator of the demo. | S-17 |

---

## 21. Traceability matrix

The matrix below is generated from the tables in this document. Each source statement lists the rows that cite it directly. Rows that cite other requirements, such as edge cases, failure scenarios and acceptance scenarios, are traced through those requirements and are not repeated here.

<!-- AUTO:MATRIX:START -->
| Source | Label | Explicit and implicit (ER, IR) | System level and other registers |
|---|---|---|---|
| S-01 | Founder framing | ER-01 | — |
| S-02 | Reinvent | ER-05 | AMB-04 |
| S-03 | Hiring mission | IR-19, IR-25 | DR-05, ASM-11, HD-03, Q-03 |
| S-04 | Quality-focused customers | IR-25 | — |
| S-05 | Candidate base | IR-21 | ASM-04, ASM-05 |
| S-06 | Affordability | IR-21 | NFR-ETH-04, ASM-03 |
| S-07 | Cost pressure | ER-03 | — |
| S-08 | Monetise assets | ER-03, IR-25 | FR-MON-10, HD-03, HD-07 |
| S-09 | Assets | IR-19, IR-20 | FR-MON-10, FR-GRO-05, LR-13, DR-05, CON-06, ASM-02, AMB-08, OOS-03, HD-17 |
| S-10 | Alternate services | ER-03 | — |
| S-11 | Population | IR-18, IR-20, IR-23, IR-24, IR-28 | FR-GRO-05, NFR-USE-04, NFR-SCL-01, NFR-SCL-02, NFR-SCL-03, LR-09, LR-13, CON-06, ASM-02, ASM-04, AMB-08, AMB-11, AMB-12, OOS-10, OOS-11, Q-04 |
| S-12 | Willingness to pay | ER-03, IR-21 | NFR-ETH-04 |
| S-13 | Dating app idea | ER-01 | AMB-16, OOS-14, HD-02 |
| S-14 | Core mandate | ER-01 | FR-PRO-01, FR-PRO-03, FR-MSG-01, NFR-ETH-03, ASM-14, ASM-17, AMB-16, AMB-17, HD-06, HD-20 |
| S-15 | Sign-ups | ER-02, IR-08, IR-20, IR-24 | FR-ACC-01, FR-ACC-04, FR-PRO-07, FR-MAT-06, FR-GRO-01, FR-GRO-02, FR-GRO-03, FR-GRO-04, FR-GRO-06, FR-NOT-02, LR-15 |
| S-16 | Revenue | ER-03, IR-06 | FR-MON-02, FR-MON-03, FR-ADM-04, LR-10, LR-11, LR-12, SEC-15, AMB-07, HD-07, HD-08 |
| S-17 | Legal | ER-04, IR-09, IR-10, IR-19, IR-20, IR-27, IR-28, IR-29 | FR-ACC-04, FR-ACC-05, FR-ACC-06, FR-ACC-07, FR-ELG-01, FR-ELG-02, FR-ELG-03, FR-ELG-04, FR-ELG-05, FR-ELG-06, FR-PRO-02, FR-PRO-03, FR-PRO-04, FR-PRO-05, FR-MAT-02, FR-MAT-03, FR-MAT-05, FR-MAT-08, FR-MSG-01, FR-MSG-03, FR-MSG-05, FR-MSG-06, FR-MSG-07, FR-SAF-01, FR-SAF-02, FR-SAF-03, FR-SAF-04, FR-SAF-05, FR-SAF-06, FR-SAF-07, FR-SAF-08, FR-SAF-09, FR-SAF-10, FR-MON-04, FR-MON-05, FR-MON-06, FR-MON-08, FR-NOT-04, FR-PRV-01, FR-PRV-02, FR-PRV-03, FR-PRV-04, FR-PRV-05, FR-ADM-03, FR-ADM-05, FR-DEM-04, FR-DEM-09, FR-AI-01, FR-AI-02, FR-AI-03, FR-AI-05, NFR-OBS-01, NFR-INT-02, NFR-ETH-01, NFR-ETH-02, LR-01, LR-02, LR-03, LR-04, LR-05, LR-06, LR-07, LR-08, LR-09, LR-10, LR-11, LR-12, LR-13, LR-14, LR-15, LR-16, LR-17, LR-18, LR-19, SEC-01, SEC-02, SEC-03, SEC-04, SEC-05, SEC-06, SEC-07, SEC-09, SEC-10, SEC-12, SEC-13, SEC-14, SEC-15, SEC-16, SEC-17, SEC-19, DR-01, DR-02, DR-03, DR-04, DR-05, DR-06, DR-07, DR-08, CON-08, CON-10, ASM-07, ASM-13, ASM-14, ASM-17, AMB-05, AMB-17, OOS-04, OOS-07, OOS-08, OOS-12, OOS-13, HD-02, HD-04, HD-05, HD-06, HD-09, HD-10, HD-14, HD-15, HD-16, HD-17, HD-20, Q-10 |
| S-18 | Own success | ER-08, IR-10, IR-13 | FR-ACC-07, FR-SAF-04, FR-MON-09, FR-GRO-04, FR-ADM-01, NFR-OBS-03 |
| S-19 | No clone | ER-05 | FR-MAT-01, FR-DIFF-01, AMB-04, HD-01 |
| S-20 | Product builder | ER-06 | FR-DIFF-01 |
| S-21 | Landscape | ER-06, IR-22 | FR-DIFF-01, FR-DIFF-02 |
| S-22 | Opportunities | ER-06 | FR-DIFF-01, FR-DIFF-02 |
| S-23 | Challenge conventions | ER-06 | FR-MAT-01, FR-MAT-07, FR-MAT-09, FR-DIFF-01, FR-DIFF-02 |
| S-24 | Different experience | ER-07, IR-02, IR-05 | FR-PRO-01, FR-PRO-06, FR-MAT-01, FR-SAF-05, FR-SAF-10, FR-GRO-01, FR-DIFF-01, FR-DIFF-03, NFR-USE-01, AMB-04, HD-04 |
| S-25 | Open direction | — | FR-DIFF-01, FRE-06, HD-01 |
| S-26 | Reasoning | ER-08, IR-05, IR-11 | FR-MAT-09, FR-GRO-01, FR-DEM-10, FR-DIFF-02, FR-AI-07, NFR-MNT-05 |
| S-27 | No checklist | — | FRE-06 |
| S-28 | Any stack | — | FRE-01 |
| S-29 | AI for code | IR-15, IR-30 | SEC-11, FRE-02, ASM-15, AMB-10, HD-14, HD-19, Q-08 |
| S-30 | Form factor | ER-17, IR-17 | FR-NOT-03, NFR-USE-02, NFR-CMP-01, NFR-CMP-02, SEC-14, CON-01, CON-11, ASM-10, AMB-06, OOS-01 |
| S-31 | Working product | ER-09, IR-06, IR-27 | FR-ACC-01, FR-ACC-02, FR-ACC-03, FR-MAT-04, FR-MAT-06, FR-MSG-02, FR-MSG-04, FR-MON-03, FR-MON-07, FR-NOT-01, NFR-PERF-03, NFR-USE-03, NFR-QA-01, NFR-INT-01, NFR-INT-03, DR-06, ASM-07, AMB-03, AMB-07, HD-08 |
| S-32 | Evaluator logins | ER-11, IR-01, IR-03 | FR-DEM-01, FR-DEM-02, FR-DEM-05, FR-DEM-07, SEC-09, ASM-08, AMB-02, AMB-18, HD-11, Q-02, Q-06 |
| S-33 | Form questions | ER-14 | — |
| S-34 | Submit via form | ER-14 | — |
| S-35 | Live app | ER-10, IR-01, IR-02, IR-04, IR-14, IR-17, IR-29 | FR-ACC-03, FR-ACC-05, FR-MSG-04, FR-ADM-02, FR-DEM-01, FR-DEM-03, FR-DEM-06, FR-DEM-08, FR-DEM-09, FR-DEM-10, FR-DIFF-03, FR-AI-04, NFR-AVL-01, NFR-AVL-02, NFR-AVL-03, NFR-AVL-04, NFR-AVL-05, NFR-AVL-06, NFR-PERF-01, NFR-PERF-02, NFR-PERF-04, NFR-USE-01, NFR-USE-02, NFR-CMP-01, NFR-A11Y-01, NFR-QA-02, NFR-OBS-02, SEC-01, DR-09, CON-01, CON-13, ASM-16, AMB-18, HD-13, Q-07 |
| S-36 | Repository | ER-12, IR-16 | NFR-MNT-02, SEC-08, CON-05, ASM-12, AMB-09, HD-12, Q-05 |
| S-37 | Run instructions | ER-13, IR-16 | NFR-MNT-01 |
| S-38 | Code reviewed in person | ER-20, IR-15 | NFR-MNT-03, NFR-MNT-05, NFR-QA-01, NFR-QA-03, SEC-18, CON-14, AMB-09 |
| S-39 | Original work | ER-15, IR-30 | CON-04, ASM-15, AMB-10 |
| S-40 | Own decisions | ER-15 | CON-04, ASM-15, AMB-10, HD-01 |
| S-41 | Public resources | — | SEC-11, FRE-03 |
| S-42 | Disclosure | ER-16, IR-30 | NFR-MNT-04, LR-14, CON-07, FRE-04, HD-19 |
| S-43 | No copying | ER-15 | CON-04 |
| S-44 | Zero spend | ER-18 | FR-ADM-02, FR-AI-04, FR-AI-06, NFR-AVL-05, NFR-PERF-04, NFR-CST-01, NFR-CST-02, LR-18, DR-08, CON-02, CON-10, FRE-05, ASM-06, AMB-15, OOS-02, OOS-04, OOS-05, OOS-06, OOS-09, OOS-13, Q-09 |
| S-45 | Form link | ER-14 | — |
| G-01 | Link location | ER-14 | — |
| G-02 | Read carefully | ER-19 | — |
| G-03 | Beyond code | ER-19 | — |
| G-04 | Rigour | IR-02, IR-05, IR-14 | NFR-AVL-03, NFR-AVL-06, SEC-18, ASM-08, HD-21 |
| G-05 | Interview date | ER-20 | NFR-AVL-01, CON-03, ASM-01, ASM-09, AMB-01, HD-13, HD-18, Q-01 |
| G-06 | Assignment-driven interview | ER-20, IR-11, IR-15 | NFR-MNT-03, CON-14 |
| F-01 | Respondent email | ER-14 | — |
| F-02 | Candidate ID | ER-14, IR-26 | — |
| F-03 | Registered email | ER-14, IR-26 | — |
| F-04 | Name | ER-14 | — |
| F-05 | Hosting link | ER-10, ER-11, ER-14, IR-14 | AMB-15 |
| F-06 | Repo link | ER-12, ER-14 | — |
| F-07 | GTM and scaling | ER-02, ER-14, IR-08, IR-18, IR-24 | FR-GRO-02, FR-GRO-03, NFR-SCL-01, NFR-SCL-03, NFR-CST-03, LR-19, AMB-13, HD-02 |
| F-08 | Monetisation | ER-03, ER-14, IR-06, IR-07, IR-18 | FR-MON-01, FR-MON-02, FR-MON-09, FR-MON-10, NFR-CST-03, NFR-ETH-04, AMB-07, HD-07 |
| F-09 | Hypothesis and assumptions | ER-14, IR-22, IR-23 | FR-DIFF-02 |
| F-10 | Journey | ER-14, IR-12 | NFR-QA-02, ASM-15, AMB-14 |
| F-11 | No credentials field | ER-11 | FR-DEM-07, CON-03, AMB-01, AMB-02, HD-11, Q-02 |

Integrity check run on 30 Nov 2026: 62 source statements, 437 defined items, 0 untraced items, 0 dangling references, 0 source statements without a citing item.
<!-- AUTO:MATRIX:END -->

---

## 22. Glossary

| Term | Meaning |
|---|---|
| Clone test | AC-12: whether a user can say in one sentence how the core experience differs from Tinder and Hinge. |
| Consent ledger | A record of who consented to what, under which version of the notice, when and how. |
| Data Fiduciary, Data Principal | DPDP terms. The fiduciary is the organisation that decides how personal data is used. The principal is the person the data is about. |
| Demo persona | A pre-built account in a known state, set up for evaluators (Appendix E). |
| DLT | TRAI's registration system for senders of commercial SMS. |
| Entitlement | The record on the server that a member may use a paid feature. |
| Idempotent | Doing an operation twice has the same effect as doing it once. |
| Intermediary, SSMI | Under the IT Act, an intermediary is a platform that hosts other people's content. A significant social media intermediary (SSMI) has more than 50 lakh registered users in India. |
| Launch density | Having enough compatible members in one place or community for the product to be useful. |
| NCII | Non-consensual intimate imagery. |
| PWA | Progressive web app: a website that can be installed and can work partly offline. |
| SGI | Synthetically generated information: AI-generated or AI-altered media, as defined in the IT Rules since February 2026. |
| SPDI Rules | The 2011 rules on sensitive personal data under the IT Act. They stay in force until DPDP's main phase. |
| Trilateration | Finding someone's location by combining distances measured from several points. |

---

## 23. References

Accessed 29 Nov 2026.

1. eLitmus, "Reinvent the Dating App" (assignment brief, Google Doc): https://docs.google.com/document/d/1NNrEoA8R3t0GFGP0p3FPJhFGOLMzHSDYCYI6gsYlc-o/edit
2. eLitmus submission form: https://docs.google.com/forms/d/e/1FAIpQLSffyFkIs6dI2WhXGbV3MVjc77iPckL4KctcBwU6hKdPJuysXQ/viewform
3. AZB & Partners (via Mondaq), "India's Digital Personal Data Protection Act: Phased Rollout and Key Compliance Milestones" (19 Nov 2025): https://webiis08.mondaq.com/india/data-protection/1706878/indias-digital-personal-data-protection-act-phased-rollout-and-key-compliance-milestones
4. Legal 500, "DPDP Act compliance mandate" (on the SPDI Rules staying in force during the transition): https://www.legal500.com/intelligence/india/privacy/dpdp-act-compliance-mandate
5. Corpbridge, "DPDP Act latest updates and timeline (2026)" (no change to the commencement dates notified as of October 2026): https://corpbridge.in/compliance/dpdp-updates. See also Ekfrazo, "DPDP Act Enforcement Date: Every Date to May 2027" (no notified change as of 23 Nov 2026): https://ekfrazo.com/resources/blogs/is-dpdp-act-in-force-enforcement-date/
6. S.S. Rana & Co (via Chambers), "MeitY plans to cut short DPDP compliance timeline": https://chambers.com/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs
7. KPMG India, "DPDP Act and Rules compliance roadmap" (December 2025): https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2025/12/dpdp-act-and-rules-compliance-roadmap.pdf.coredownload.pdf
8. S.S. Rana & Co (via Bar & Bench), "MeitY notifies final Digital Personal Data Protection Rules, 2025" (on the one-year retention in Rule 8(3)): https://www.barandbench.com/amp/story/law-firms/view-point/meity-notifies-final-digital-personal-data-protection-rules-2025
9. Khaitan & Co, ERGO, "IT Rules Amendment" (16 Feb 2026): https://khaitanco.com/sites/default/files/2026-02/ERGO%20-%20IT%20Rules%20Amendment%20-%2016%20February%202026.pdf
10. Business Standard, "Govt toughens rules on AI content, mandates 3-hour takedown timeline" (10 Feb 2026): https://business-standard.com/technology/tech-news/it-ministry-shortens-takedown-timelines-intermediaries-ai-content-rules-126021001625_1.html
11. Mondaq, "MeitY Notifies The IT Amendment Rules 2026" (on reminding users every 3 months): https://www.mondaq.com/india/social-media/1747176/meity-notifies-the-it-amendment-rules-2026
12. Linklaters, "India: new and onerous cyber security framework and breach reporting obligations" (CERT-In, May 2022): https://www.linklaters.com/en/insights/blogs/digilinks/2022/may/india-new-and-onerous-cyber-security-framework-and-breach-reporting-obligations
13. Khaitan & Co, "Stricter Regulations on E-Commerce: The Consumer Protection (E-Commerce) Rules 2020": https://khaitanco.com/thought-leaderships/Stricter-Regulations-on-E-Commerce-The-Consumer-Protection-E-Commerce-Rules-2020
14. Deloitte India, "Tax alert: The Guidelines for Prevention and Regulation of Dark Patterns, 2023": https://www2.deloitte.com/in/en/pages/tax/articles/tax-alert-the-guidelines-for-prevention-and-regulation-of-dark-patterns-2023.html
15. Tuli & Co (via Mondaq), "CCPA's Guidelines On Dark Patterns: An Overview" (September 2026; on the June 2025 self-audit advisory): https://www.mondaq.com/article/1844140/ccpas-guidelines-on-dark-patterns-an-overview
16. Business Today, "Now control your auto-debit payments: RBI's new rules explained" (April 2026): https://www.businesstoday.in/personal-finance/banking/story/now-control-your-auto-debit-payments-rbis-new-rules-explained-526860-2026-04-22
17. Digital Policy Alert, "Online Matrimonial and Dating Services (Promotion and Regulation) Bill 2026 introduced to Parliament": https://digitalpolicyalert.org/event/37913-online-matrimonial-and-dating-services-promotion-and-regulation-bill-2026-bill-no-viii-of-2026-introduced-to-parliament
18. Free Press Journal, "India's Parliamentary Panel Recommends Stricter Online ID Rules" (24 Mar 2026): https://www.freepressjournal.in/tech/indias-parliamentary-panel-recommends-stricter-online-id-rules-kyc-for-instagram-dating-apps-games
19. ThePrint, "Hinge is trying to change how Indians date" (11 Oct 2026): https://theprint.in/opinion/the-dating-story/hinge-india-dating-apps-safety-features/3068467/
20. Fly.io, "Top Heroku Alternatives" (Heroku's free plans ended on 28 Nov 2022): https://fly.io/learn/heroku-alternatives/

---

## Appendix A: Product thesis template

Use this template to make decision HD-01. Keep it to one page.

```markdown
# Product thesis (HD-01)
1. Segment: who exactly (start from S-11), roughly how many, and where they are.
2. Problem: what goes wrong for them today, the evidence (interviews, app reviews, data), and how often and how badly it hurts.
3. Convention challenged: what incumbents do, and which assumption you reject (S-23).
4. Insight: why your approach works for this segment, and what advantage eLitmus has (S-09).
5. Experience: the core loop in 3–5 steps, and what an evaluator will see in 3 minutes.
6. Hypotheses: H1–H3, each as "If we do X, then Y will happen, measured by Z, and it counts as success if Z reaches N".
7. Growth: how the first 1,000 members arrive and why they stay, plus the plan for getting enough people in one place.
8. Revenue: what stays free, what is paid, and who else pays.
9. Risks: safety, legal, gender balance, the cold start and the brand.
10. Non-goals: what you will deliberately not build.
```

## Appendix B: Decision record template

```markdown
# ADR-NNN: <title>
- Date:
- Status: proposed | accepted | superseded by ADR-MMM
- Context: the forces at play, with requirement IDs
- Options considered: 2–4, with pros and cons
- Decision: what was chosen and why
- Consequences: the trade-offs accepted and any follow-ups
```

## Appendix C: Journey log template

This log feeds form question 10 (F-10).

| Day | Date | Hours | What I did | Decisions (ADR IDs) | AI help used | Evidence (commit or link) |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## Appendix D: Dark-pattern checklist for dating monetisation

The pattern names come from the 2023 CCPA guidelines (LR-10). The examples and rules are written for this product.

| Pattern | How it shows up in dating apps | Rule for this product |
|---|---|---|
| False urgency | "Only 2 spots left in tonight's batch" when that isn't true, or countdowns that reset | Claims about scarcity or time limits only when they are true and can be checked |
| Basket sneaking | Boosts or add-ons already added at checkout | Nothing is added without an explicit choice |
| Confirm shaming | "No thanks, I'd rather stay single" as the decline button | Neutral wording on every decline |
| Forced action | Making members share their contacts, or upgrade, to use something promised as free | Free features stay free, and sharing contacts is never required |
| Subscription trap | Cancelling is buried in menus or needs a call or email | Cancel from the same place, in no more steps than buying |
| Interface interference | A bright "Upgrade" button next to a hidden "Continue free" | Every choice gets equal prominence |
| Bait and switch | A feature is advertised as free and then paywalled at the moment of use | Any paywall is disclosed before the action |
| Drip pricing | A price shown without tax, with extra charges at the end | The tax-inclusive price is shown up front |
| Disguised advertisement | Sponsored profiles or events that look organic | A clear "Sponsored" label |
| Nagging | Repeated upgrade pop-ups | A cap on how often they appear, and a dismissal is respected |
| Trick question | Confusing double negatives in consent or cancellation flows | Plain wording with only one possible meaning |
| SaaS billing | A trial turns into a paid plan silently, or a subscription renews without notice | A reminder before every conversion and every renewal |
| Rogue malware | Installing software the user didn't ask for | Never install anything, and no deceptive downloads |
| Fake activity (dating-specific) | "Someone likes you!" teasers or "online now" badges that aren't true | Every activity signal is real (NFR-ETH-01) |

## Appendix E: Proposed demo personas

These are proposals ⚠️ HD-21. (v0.3: instead of 2–3 shared sets, every login opens a new sandbox seeded with these personas, so evaluators never collide (E2). PRODUCT_THESIS.md v0.2 §4.3 names the demo personas.)

| Persona | Purpose | State |
|---|---|---|
| New member | Onboarding from scratch | Verified, with an empty profile |
| Active A | The core loop | A complete profile, 3 matches and 2 live conversations, one of them with Active B |
| Active B | The other side of Active A | Matched with Active A |
| Premium | Paid features | An active entitlement |
| Free at limit | The paywall | Sitting right at the free limit |
| Moderator (demo) | Moderation | A restricted role, with seeded reports that include a high-severity one |
| Cold-start city | The empty state | Located where there are few members |

---

## Appendix G: Scope class by requirement (v0.3)

Generated by `tools/scope_classes.py`, which is the single source for this appendix, REQUIREMENTS_REVISIONS.md §4.3 and VALIDATION_MATRIX.md. Classes and applicability are defined in §0.6. The 17 proposed rows (the new events group and the other proposed safety, legal, security and demo rows) are classified in REQUIREMENTS_REVISIONS.md §4.3.

| Section | ID | Priority (v0.3) | Class | In the D2-lite submission | Reason |
|---|---|---|---|---|---|
| §4 | ER-01 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-02 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-03 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-04 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-05 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-06 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-07 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-08 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-09 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-10 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-11 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-12 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-13 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-14 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-15 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-16 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-17 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-18 | SHOULD | A | In | Explicit in the brief or form |
| §4 | ER-19 | MUST | A | In | Explicit in the brief or form |
| §4 | ER-20 | MUST | A | In | Explicit in the brief or form |
| §5 | IR-01 | MUST | B | In | One evaluator sees both sides with the persona switcher; a proposed pair link is optional |
| §5 | IR-02 | MUST | B | In | The core loop is reachable in about 3 minutes with stage controls (AC-T1) |
| §5 | IR-03 | MUST | B | In | Each login opens its own sandbox (E2) |
| §5 | IR-04 | MUST\* | B | In | Each sandbox has its own clock and stage controls (E2) |
| §5 | IR-05 | MUST | B | In | The landing page states the problem, audience, difference and demo notice (AC-T7) |
| §5 | IR-06 | MUST | A | In | Derived from F-08's wording; a paid seat is visible and usable through a labelled simulated checkout |
| §5 | IR-07 | MUST | A | In | Written answer to F-08: nothing useful is paywalled; seats only (thesis §10) |
| §5 | IR-08 | SHOULD | C | Adapted | v0.3 SHOULD. The product shows how members would arrive (invitation, waitlist, density rule) in synthetic form; measuring a funnel is a launch item |
| §5 | IR-09 | MUST | D | Adapted | The demo shows its notices and labels and holds no real data; legal duties of a real service are launch gates |
| §5 | IR-10 | MUST | B | In | Block, report and scoped moderation exist in every sandbox |
| §5 | IR-11 | MUST | A | In | Decision logs (SOLUTION_EVALUATION.md §10) and ADRs in the repository |
| §5 | IR-12 | MUST | A | In | The journey log answers F-10 in the owner's words |
| §5 | IR-13 | SHOULD | C | Adapted | Metrics and hypotheses are written (thesis §12); instrumenting them is a launch item. Synthetic events never count |
| §5 | IR-14 | MUST | B | In | Tagged release; the URL is stable through the evaluation window |
| §5 | IR-15 | MUST | A | In | The owner explains all code in the interview (S-38) |
| §5 | IR-16 | MUST | B | In | No secrets in the repository; licences recorded |
| §5 | IR-17 | MUST | B | In | Responsive on phone and laptop (AC-T1, AC-T7) |
| §5 | IR-18 | SHOULD | C | In | Written scaling and cost notes (thesis §10, §11) |
| §5 | IR-19 | MUST | D | Launch | No eLitmus data in the demo; separating dating from hiring data is a launch duty |
| §5 | IR-20 | MUST | D | Launch | No outreach before eLitmus authorises an opt-in channel |
| §5 | IR-21 | SHOULD | C | In | ₹299 a seat after a free first table (written) |
| §5 | IR-22 | MUST | A | In | Written analysis (PRODUCT_RESEARCH.md §5.6; SOLUTION_EVALUATION.md §12) |
| §5 | IR-23 | MUST | A | In | Answer to F-09 (thesis §2) |
| §5 | IR-24 | MUST | A | In | Answer to F-07 (thesis §11, density rule) |
| §5 | IR-25 | SHOULD | D | Adapted | Demo: no eLitmus logo or affiliation claim. Brand decision with eLitmus at launch |
| §5 | IR-26 | MUST | A | In | Form details ready (F-01–F-04) |
| §5 | IR-27 | MUST | B | In | Synthetic people, venues and verification are labelled |
| §5 | IR-28 | SHOULD | B | In | Seating with reciprocal candidates and an explained queue (E1). Proposed MUST (RV-15) |
| §5 | IR-29 | MUST | B | In | Synthetic-only notice; sandbox expiry; only technical logs |
| §5 | IR-30 | SHOULD | A | In | AI-use note in the README |
| §6 | FR-ACC-01 | MUST | D | N/A | No real sign-up in the public demo (AP-3). An optional in-sandbox walkthrough (S2) uses made-up details. Launch: E5 |
| §6 | FR-ACC-02 | MUST | B | Adapted | Demo-login sessions: sign in, stay signed in, sign out |
| §6 | FR-ACC-03 | MUST | D | N/A | No real accounts to recover in the demo |
| §6 | FR-ACC-04 | MUST | D | N/A | No real accounts; a new sandbox per login is by design |
| §6 | FR-ACC-05 | SHOULD | D | N/A | No sign-up to protect; demo logins and sandbox creation are rate-limited (SEC-07) |
| §6 | FR-ACC-06 | MUST | B | Adapted | 'Delete this sandbox' removes everything at once; account pause and deletion are for launch |
| §6 | FR-ACC-07 | MUST | B | In | Member and moderator personas scoped to the sandbox (E2); host and admin are launch roles |
| §6 | FR-ELG-01 | MUST | D | Adapted | Synthetic personas are adults. An age gate appears in the S2 walkthrough if built. Age assurance is a launch item |
| §6 | FR-ELG-02 | MUST | B | In | The demo and privacy notice appears before the first interaction |
| §6 | FR-ELG-03 | MUST | D | N/A | No optional uses of real personal data in the demo |
| §6 | FR-ELG-04 | MUST | D | N/A | No consents collected in the demo |
| §6 | FR-ELG-05 | SHOULD | C | In | A community guidelines page |
| §6 | FR-ELG-06 | SHOULD | D | Launch | Notices of material change to real members |
| §6 | FR-PRO-01 | MUST | B | Adapted | Synthetic profiles: first name, age band, one chosen line, intent |
| §6 | FR-PRO-02 | MUST\* | D | N/A | No photos (PD-07) |
| §6 | FR-PRO-03 | MUST | B | In | Who each member seeks drives reciprocal seating; never shown to others |
| §6 | FR-PRO-04 | MUST | B | In | Visibility by role and stage (thesis §4.4) |
| §6 | FR-PRO-05 | MUST | B | In | Orientation and seeking are private; caste, religion, income, employer and diet are not collected |
| §6 | FR-PRO-06 | COULD | C | Adapted | 'Verified cohort member (simulated)' label |
| §6 | FR-PRO-07 | COULD | C | Deferred | Profile guidance is unnecessary with synthetic profiles; reconsider at launch |
| §6 | FR-MAT-01 | MUST | B | In | Seating plus private picks (thesis §4) |
| §6 | FR-MAT-02 | MUST | B | In | Never seated with yourself, blocked people or past tablemates |
| §6 | FR-MAT-03 | MUST | B | In | No contact without a mutual pick (AC-T4) |
| §6 | FR-MAT-04 | MUST | B | In | Exactly one match per pair, created at window close |
| §6 | FR-MAT-05 | MUST | B | In | Unmatch ends access for both at once |
| §6 | FR-MAT-06 | SHOULD | B | In | Queue position and reason shown |
| §6 | FR-MAT-07 | SHOULD | B | In | Seats by waiting time; no paid or referral priority (E1) |
| §6 | FR-MAT-08 | MUST\* | D | N/A | No device location; members choose an area cluster (PD-12) |
| §6 | FR-MAT-09 | COULD | C | In | A one-line explanation of how the table was formed |
| §6 | FR-MSG-01 | MUST | B | In | Text messages between matches; no contact details exchanged by the product |
| §6 | FR-MSG-02 | MUST | B | In | Delivered once, in order (polling) |
| §6 | FR-MSG-03 | MUST | B | In | Block, report and unmatch on every conversation |
| §6 | FR-MSG-04 | SHOULD | C | Deferred | Polling is acceptable; realtime is optional (PoC-2) |
| §6 | FR-MSG-05 | SHOULD | B | Adapted | Text only; no media in chat |
| §6 | FR-MSG-06 | COULD | C | Deferred | Risky-pattern tips; reconsider at launch |
| §6 | FR-MSG-07 | MUST | B | In | Rate limits on messages |
| §6 | FR-SAF-01 | MUST | B | In | Block takes effect at once everywhere |
| §6 | FR-SAF-02 | MUST | B | In | Report a line, a message or in-person conduct, under a category |
| §6 | FR-SAF-03 | MUST | B | In | Interim restriction for high-severity categories within 1 minute (legal timings corrected in v0.3) |
| §6 | FR-SAF-04 | MUST | B | In | Severity-ordered queue for the sandbox's moderator persona |
| §6 | FR-SAF-05 | SHOULD | C | Adapted | Simulated, labelled cohort check; real verification at launch (E5) |
| §6 | FR-SAF-06 | MUST | B | In | Safety centre page with 112 and a review target |
| §6 | FR-SAF-07 | SHOULD | D | Launch | Ban-evasion detection needs real accounts |
| §6 | FR-SAF-08 | MUST | B | Adapted | Grievance page with a contact; ticketing is a launch item |
| §6 | FR-SAF-09 | SHOULD | C | Adapted | Appeal of a moderator decision inside the sandbox (AC-T5) |
| §6 | FR-SAF-10 | COULD | D | Deferred | Date-safety tools such as share-my-plan; reconsider for the pilot |
| §6 | FR-MON-01 | MUST | A | In | The core value is free: first table, picks, matches, messages |
| §6 | FR-MON-02 | MUST | A | In | The paid seat is visible, with its price and what it covers |
| §6 | FR-MON-03 | SHOULD | C | Adapted | Labelled simulated purchase end to end; no provider (E6 only if added) |
| §6 | FR-MON-04 | MUST | B | In | Price in INR including GST, and terms, before confirming |
| §6 | FR-MON-05 | MUST | B | In | Cancelling a seat is as easy as confirming it |
| §6 | FR-MON-06 | MUST | D | N/A | No trials or subscriptions |
| §6 | FR-MON-07 | MUST | B | In | Idempotent holds, payments and callbacks (E3) |
| §6 | FR-MON-08 | MUST | B | In | Money never buys queue position, visibility or safety exceptions |
| §6 | FR-MON-09 | SHOULD | D | Launch | Revenue funnel measurement needs real members |
| §6 | FR-MON-10 | COULD | D | Launch | Venue fees and sponsored tables are hypotheses |
| §6 | FR-GRO-01 | MUST | A | In | Public landing page (AC-T7) |
| §6 | FR-GRO-02 | SHOULD | C | Deferred | Invitations without queue priority; reconsider for the pilot (F13) |
| §6 | FR-GRO-03 | SHOULD | C | Adapted | The density rule is explained in the product and the answers; operating it is a launch item |
| §6 | FR-GRO-04 | SHOULD | D | Launch | Funnel analytics need real members |
| §6 | FR-GRO-05 | COULD | C | Adapted | Simulated cohort onboarding in the optional S2 walkthrough |
| §6 | FR-GRO-06 | COULD | C | In | Link preview metadata |
| §6 | FR-NOT-01 | SHOULD | C | In | In-app banners for offers, reveals and results |
| §6 | FR-NOT-02 | COULD | D | N/A | No email in the demo |
| §6 | FR-NOT-03 | COULD | C | Deferred | Web push needs a PWA; later |
| §6 | FR-NOT-04 | MUST | D | N/A | No outbound messages in the demo; in-app equivalents only |
| §6 | FR-PRV-01 | SHOULD | D | Deferred | A data summary for real members; in the demo the sandbox is the whole dataset |
| §6 | FR-PRV-02 | MUST | B | Adapted | A persona's preview line can be edited |
| §6 | FR-PRV-03 | MUST | B | Adapted | 'Delete this sandbox' removes its data at once (AC-T8) |
| §6 | FR-PRV-04 | MUST | B | In | Privacy and grievance contacts on a page |
| §6 | FR-PRV-05 | COULD | D | Launch | Nominee rights for real members |
| §6 | FR-ADM-01 | SHOULD | D | Deferred | Operations dashboard; synthetic numbers would mislead |
| §6 | FR-ADM-02 | MUST | B | Adapted | An owner-only switch for read-only or maintenance mode; nothing global is reachable from the web |
| §6 | FR-ADM-03 | MUST | B | Adapted | Moderator actions are logged within the sandbox |
| §6 | FR-ADM-04 | SHOULD | C | Deferred | Configuration-driven pricing and flags; later |
| §6 | FR-ADM-05 | COULD | D | Launch | Rights and law-enforcement request workflow |
| §6 | FR-DEM-01 | MUST | B | In | Seeded personas covering the main states, in every sandbox |
| §6 | FR-DEM-02 | MUST | B | Adapted | Persona switcher inside one sandbox; the proposed pair link is optional |
| §6 | FR-DEM-03 | MUST | B | In | About 20 synthetic members per sandbox, varied |
| §6 | FR-DEM-04 | MUST | B | In | Labelled synthetic profiles and fictional venues |
| §6 | FR-DEM-05 | MUST | B | Adapted | Reset and delete per sandbox; 7-day expiry instead of a global nightly reset (E2) |
| §6 | FR-DEM-06 | SHOULD\* | B | In | Stage controls on the sandbox clock (E2) |
| §6 | FR-DEM-07 | SHOULD | B | In | One-click entry plus published demo logins |
| §6 | FR-DEM-08 | COULD | C | Deferred | Scripted responders; the persona switcher covers the other side |
| §6 | FR-DEM-09 | MUST | B | In | Synthetic-demo notice (AC-T7) |
| §6 | FR-DEM-10 | SHOULD | B | In | Short evaluator guide in the app and the README |
| §6 | FR-DIFF-01 | MUST | A | In | Specified in thesis §4 and §6 |
| §6 | FR-DIFF-02 | MUST | A | In | User problem and evidence recorded (thesis §1, §5) |
| §6 | FR-DIFF-03 | MUST | B | In | Reachable from a persona within 3 minutes (AC-T1, AC-T9) |
| §6 | FR-AI-01 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-02 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-03 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-04 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-05 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-06 | MUST\* | D | N/A | No AI features in the product (PD-17) |
| §6 | FR-AI-07 | SHOULD\* | D | N/A | No AI features in the product (PD-17) |
| §7 | NFR-AVL-01 | MUST | B | In | Live through 22 Dec 2026 (target, monitored, not guaranteed) |
| §7 | NFR-AVL-02 | MUST | B | Adapted | Light external check, only if the host's terms allow it (E4) |
| §7 | NFR-AVL-03 | MUST | B | In | Cold start measured and disclosed; warm landing within 3 s (AC-T10) |
| §7 | NFR-AVL-04 | MUST | B | In | Every sandbox is rebuilt from seed scripts |
| §7 | NFR-AVL-05 | MUST | B | In | E4 checks expiry, sleep and quotas before the host is chosen |
| §7 | NFR-AVL-06 | MUST | B | In | Tagged releases after submission |
| §7 | NFR-PERF-01 | SHOULD | C | In | Core Web Vitals checked on the landing page |
| §7 | NFR-PERF-02 | SHOULD | C | In | Responsive once warm (AC-T10) |
| §7 | NFR-PERF-03 | SHOULD | C | Adapted | Polling interval stated; realtime optional |
| §7 | NFR-PERF-04 | SHOULD | D | N/A | No member images |
| §7 | NFR-USE-01 | MUST | B | In | Core loop within 3 minutes for 3 testers (AC-T1) |
| §7 | NFR-USE-02 | MUST | B | In | Phones and desktops |
| §7 | NFR-USE-03 | SHOULD | C | In | Basic empty, loading and error states |
| §7 | NFR-USE-04 | SHOULD | C | In | Plain copy for Indian users |
| §7 | NFR-CMP-01 | MUST | B | In | Latest two versions of the major browsers |
| §7 | NFR-CMP-02 | COULD | C | Deferred | PWA install and offline shell; later |
| §7 | NFR-A11Y-01 | SHOULD | C | Adapted | Keyboard access, contrast and labels on the core flow; a full WCAG audit later |
| §7 | NFR-SCL-01 | MUST | C | In | Written path to scale |
| §7 | NFR-SCL-02 | SHOULD | C | Deferred | Settled at architecture |
| §7 | NFR-SCL-03 | SHOULD | C | In | Capacity assumptions stated (thesis §4.6, §10) |
| §7 | NFR-CST-01 | SHOULD | A | In | ₹0 a month; S-44 says spending is not expected, so no paid service without the owner's approval |
| §7 | NFR-CST-02 | MUST | B | In | Caps on sandboxes, logins and messages |
| §7 | NFR-CST-03 | SHOULD | C | Deferred | Cost per active member at scale; later |
| §7 | NFR-MNT-01 | MUST | A | In | Fresh clone runs from the README (S-37) |
| §7 | NFR-MNT-02 | MUST | B | In | Documented environment configuration |
| §7 | NFR-MNT-03 | SHOULD | C | In | Readable, linted code |
| §7 | NFR-MNT-04 | MUST | A | In | Third-party inventory (S-42) |
| §7 | NFR-MNT-05 | SHOULD | C | In | Architecture overview and ADRs, after architecture |
| §7 | NFR-QA-01 | SHOULD | B | In | Automated invariant tests; proposed MUST (RV-46) because AC-T2–AC-T6 depend on them |
| §7 | NFR-QA-02 | MUST | B | In | Smoke checklist on the deployed URL |
| §7 | NFR-QA-03 | COULD | C | In | Tests on every push, with any free CI |
| §7 | NFR-OBS-01 | SHOULD | C | Adapted | Minimal structured logs without personal data |
| §7 | NFR-OBS-02 | SHOULD | C | Deferred | Error alerting; later |
| §7 | NFR-OBS-03 | SHOULD | D | Launch | Product analytics need real members |
| §7 | NFR-INT-01 | MUST | B | In | Picks, matches, messages and payments stay consistent (E3) |
| §7 | NFR-INT-02 | MUST | B | In | Block, unmatch and delete carry through everywhere |
| §7 | NFR-INT-03 | SHOULD | B | In | Times stored in UTC, shown in IST; the sandbox clock is an offset |
| §7 | NFR-ETH-01 | MUST | B | In | No dark patterns; synthetic activity is labelled |
| §7 | NFR-ETH-02 | SHOULD | B | In | Caste, religion and skin tone are never collected |
| §7 | NFR-ETH-03 | SHOULD | B | In | Inclusive copy, with honest limits on inclusion |
| §7 | NFR-ETH-04 | SHOULD | C | In | Price within reach of early-career members |
| §8 | LR-01 | MUST | D | Adapted | Demo: synthetic adults only. Launch: age assurance |
| §8 | LR-02 | MUST | D | Adapted | Demo: a short notice covering the host's technical logs. Launch: full notice and consent |
| §8 | LR-03 | MUST | D | Adapted | Demo: delete the sandbox. Launch: rights of data principals |
| §8 | LR-04 | MUST | B | In | Security safeguards for the demo (SEC-01–SEC-18) |
| §8 | LR-05 | MUST | D | Adapted | Demo: incident runbook (SEC-19). Launch: breach notification |
| §8 | LR-06 | MUST | D | Adapted | Demo: 7-day sandbox expiry. Launch: retention schedule (HD-09) |
| §8 | LR-07 | MUST | D | Launch | Intermediary duties; the demo makes no compliance claim and no 24/7 claim |
| §8 | LR-08 | MUST | D | N/A | No AI-generated or synthetic media |
| §8 | LR-09 | SHOULD | D | N/A | Scale thresholds are far away |
| §8 | LR-10 | MUST | B | Adapted | Demo: price and terms before confirming; easy cancellation. Launch: full consumer-protection review |
| §8 | LR-11 | MUST | D | N/A | No real payments (simulated checkout) |
| §8 | LR-12 | SHOULD | B | Adapted | Demo: GST-inclusive price shown (assumed rate). Launch: invoices |
| §8 | LR-13 | MUST | D | Launch | No eLitmus candidate data used |
| §8 | LR-14 | MUST | A | In | Licences, third-party inventory, working name, no eLitmus marks; trademark search before launch |
| §8 | LR-15 | SHOULD | D | N/A | No SMS, WhatsApp or email channels |
| §8 | LR-16 | MUST | D | Launch | Law-enforcement requests |
| §8 | LR-17 | MUST | D | Launch | Children: synthetic adults only in the demo |
| §8 | LR-18 | SHOULD | D | Launch | Hosting region recorded at E4; no real personal data in the demo |
| §8 | LR-19 | SHOULD | C | In | Regulatory watchlist (written) |
| §9 | SEC-01 | MUST | B | In | Protects the public demo |
| §9 | SEC-02 | MUST | B | Adapted | Demo logins are public by design and unlock only a new sandbox; random HttpOnly session tokens; strong authentication for real members at launch |
| §9 | SEC-03 | MUST | B | In | Protects the public demo |
| §9 | SEC-04 | MUST\* | D | N/A | No location |
| §9 | SEC-05 | MUST | D | N/A | No media uploads |
| §9 | SEC-06 | MUST | B | In | Protects the public demo |
| §9 | SEC-07 | MUST | B | In | Protects the public demo |
| §9 | SEC-08 | MUST | B | In | Protects the public demo |
| §9 | SEC-09 | MUST | B | In | Protects the public demo |
| §9 | SEC-10 | MUST | B | In | Protects the public demo |
| §9 | SEC-11 | SHOULD | B | In | Protects the public demo |
| §9 | SEC-12 | SHOULD | B | Adapted | No discovery to scrape; previews only to confirmed tablemates |
| §9 | SEC-13 | MUST | B | In | Protects the public demo |
| §9 | SEC-14 | SHOULD | C | Adapted | No photos to leak; text screenshots can't be prevented |
| §9 | SEC-15 | MUST | D | N/A | No card or bank fields at all (simulated checkout) |
| §9 | SEC-16 | SHOULD | B | In | Protects the public demo |
| §9 | SEC-17 | MUST | B | In | Protects the public demo |
| §9 | SEC-18 | SHOULD | B | In | Protects the public demo |
| §9 | SEC-19 | MUST | B | Adapted | A short runbook: take down, reset, restore |
| §10 | DR-01 | MUST | B | In | Data invariant for the demo |
| §10 | DR-02 | MUST | B | In | Data invariant for the demo |
| §10 | DR-03 | MUST | B | In | Data invariant for the demo |
| §10 | DR-04 | MUST | B | In | Data invariant for the demo |
| §10 | DR-05 | MUST | D | Launch | No eLitmus data in the demo |
| §10 | DR-06 | MUST | B | In | Data invariant for the demo |
| §10 | DR-07 | SHOULD | D | Launch | No analytics in the demo |
| §10 | DR-08 | MUST | B | In | Data invariant for the demo |
| §10 | DR-09 | SHOULD | B | In | Data invariant for the demo |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 29 Nov 2026 | First baseline, analysed from the brief, the generic instructions and the live form |
| 0.2 | 29 Nov 2026 | Applied two facts supplied by the owner. (1) The owner is Saksham. (2) The submission deadline is 7 Dec 2026: AMB-01, ASM-01 and Q-01 are marked resolved, and CON-03, HD-18 and the §0.2 and §0.3 rows are updated, with the v0.1 wording kept where it changed. No requirement was added, removed or reprioritised. Changes proposed after product research (RV-03 onwards) are in REQUIREMENTS_REVISIONS.md, awaiting approval |
| 0.3 | 30 Nov 2026 | Gate A remediation. Only corrections that come from the sources or the law, not product choices. **Source corrections from probe E0:** §2 provenance with stored captures; ER-02 and ER-03 reworded (explain in writing; the in-product parts are IR-06 and IR-08); ER-11 access route (published synthetic demo logins, a sandbox per login); CON-02 ("not expected to spend", not "expected not to spend"); CON-12; AMB-02 and Q-02 resolved. **Legal precision:** FR-SAF-03's 2-hour statement limited to the Rule 3(2)(b) categories. **Reprioritised:** IR-08 MUST to SHOULD (derived; real funnel measurement is a launch item). **Added:** §0.6 and Appendix G (scope classes A–D and applicability for all 234 requirements); the applicability column in §10.1 (photos, location, employer and diet not collected; picks deleted at window close; demo sandboxes). **Aligned with the Gate A proposals, marked as proposals:** CON-09, Q-06, HD-06, HD-11, HD-13, AC-17, NFR-QA-01, Appendix E and the §17.2 definition of done. Every previous wording is quoted in the row it changed. No requirement was deleted. Proposed product changes are RV-31–RV-46 in REQUIREMENTS_REVISIONS.md |
