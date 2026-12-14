# From intent to delivery plan: the map of the work, the record it fills and the moves an agent makes

This document has five parts: **Overview**, **How it works**, **The moves**, **The record in detail**, **Earlier work**. The companion is [02-capability-knowledge-bases.md](02-capability-knowledge-bases.md).

## Overview

Date: 2026-12-14. Written for a team designing the skills behind two enterprise product agents, [intent shaping](../define-shaping-and-dependency-agents/05-concept-intent-shaping.md) and [delivery dependency mapping](../define-shaping-and-dependency-agents/06-concept-delivery-dependency-mapping.md), in a large, matrixed, platform-centric, regulated organisation. The running example is fictional: a card issuer wants to let a parent cap a child's card spending.

Coding is already scaling, and intent can scale with it. Both agents share one goal. They help product owners state their intent faster, with less effort and to a higher standard, with fewer requirements and dependencies missed, in a form that spec-driven development can use directly ([overview](../define-shaping-and-dependency-agents/00-overview.md)).

The work between an idea and a build-ready package is analytical and creative at once. No two owners do it in the same order. One arrives with a phrase. Another has already chosen the channel and the platform and needs the reasoning filled in behind that choice.

So this design sets out three things instead of a fixed pipeline.

- A **map** of the work across six phases and seventeen steps, each a place the work can be.
- A **record** the work fills, kept as one shared set of linked items that can be entered in any order (see How it works and The record in detail).
- The **moves** an agent makes on that record when the owner asks or when the agent spots a gap (see The moves), drawing on the companion knowledge bases ([02-capability-knowledge-bases.md](02-capability-knowledge-bases.md)).

The agent acts as an analyst and coach who keeps the record consistent. It works by judgment. Hard checks run at only three commitment points, where an ask, a decision or a build package leaves the session.

### The map of the work

The numbers label places on the map. They do not set an order.

| # | Phase | Its job | Steps | Part of the record it fills | What it gives | How we judge it |
|---|---|---|---|---|---|---|
| 1 | **Shape** (intent shaping) | Turn an idea into an intent someone could disagree with | 1.1 Capture and restate · 1.2 Isolate the core · 1.3 Fix the outcome and its measure | Intent brief `INT` | One agreed statement of the problem, who has it and the outcome that shows it is solved, before anyone commits to a solution. Later items trace back to it. | Complete: problem, who has it, outcome, measure and guardrails filled, each with its basis. Quality: problem kept apart from any solution; owner agrees after few corrections; measure can move in the first release. |
| 2 | **Specify** (requirements development) | State what any solution must satisfy, wanted and imposed | 2.1 Derive intrinsic requirements · 2.2 Find extrinsic requirements · 2.3 Make the set checkable | Requirements register `R-nnn` | Everything a solution must satisfy, wanted and imposed, in one register. Obligations are found before design instead of at review. | Complete: every requirement traces to the intent or an obligation; every obligation domain has requirements or a recorded "none applies, because". Quality: each has a testable fit criterion and names no solution. Over time: requirements found after the package, per change. |
| 3 | **Solve** (solutioning) | Lay out distinct ways to meet the requirements, feature by feature | 3.1 Generate candidate solutions · 3.2 Decompose into features | Solution options `SOL-x` and feature map `F-nn` | Real alternatives broken into features, so the choice is made between options instead of defended after the fact. | Complete: two or more solutions, or a recorded reason for one; each requirement in scope covered in every live solution or shown as a gap. Quality: solutions differ in approach beyond small variations; shared features appear once. |
| 4 | **Map** (dependency mapping) | For every feature, find what must be built, consumed or changed, and on whose terms | 4.1 Name the capability needs · 4.2 Match providers · 4.3 Test the fit and set the route · 4.4 Read the terms | Dependency map `DEP-nnn` and constraints `CON-nn` | For every feature, what it depends on, who owns that and on what terms, found before the decision instead of during delivery. | Complete: every capability need has a provider or gap entry; every dependency has a source or is on the could-not-find list; every constraint names who imposes it. Quality: fit tested against requirement criteria; lead times state their basis. Over time: share of actual delivery dependencies found on replayed past changes. |
| 5 | **Decide** (decisions) | Choose a solution and its scope with the delivery cost in view | 5.1 Assemble the options picture · 5.2 Pull scope levers · 5.3 Choose and record | Decision record `D-nnn` | A choice of solution and scope made with delivery cost in view, written down with what it rests on for auditors or later review. | Complete: decider named, options picture attached, everything it rests on confirmed or listed as an accepted assumption. Quality: nothing under it stale; pulled levers name who pulled them; no lever removes an applicable obligation. Over time: how often decisions reopen, and why. |
| 6 | **Plan** (delivery planning) | Turn the choice into a sequence and a build-ready package | 6.1 Sequence the plan · 6.2 Package and hand off | Delivery plan `PLN` and delivery package `PKG` | A sequence and a build-ready package that spec-driven development can use directly, with blocked work and open items in plain view. | Complete: every task traces to a feature; blocked tasks list the ask they wait on; every date states its basis. Quality: first slice can move the outcome measure; each open item has an owner. Over time: how often delivery sends a package back, and time and owner effort from idea to package against today. |
| All | **Across the record** | Keep the whole change in one place, filled in any order | Back-fill · Ask an owner · Critique · Re-check what is stale · Write back | Every part, and the readiness view | One version of the change. Start anywhere and see what is missing. Each item shows whether it was stated, sourced or inferred. Changes mark affected items stale. Answers and gaps go back to the knowledge base. | Code counts: links filled; items still inferred or unconfirmed under each commitment point; stale items; contradictions. Judgment: whether that is enough for a change of this size, with a reason the owner can challenge. Over time: share of asks answered by the knowledge base without a new question. First pilot sets baselines. |

### One change in motion

1. **Start in the middle.** An owner arrives with a pinned choice: put a cap settings screen in the mobile app (`F-10`, recorded as owner constraint `CON-05`), using the authorisation platform.
2. **Back-fill.** The agent records `F-10` and `CON-05` as stated. It then infers the solution `SOL-A`, the core intent in `INT` ("The primary cardholder sets a spending cap on an authorised user's card"), and the outcome ("Parents keep the card in the teen's hands and stay in control"), and asks the owner to confirm.
3. **Screen and map.** Screening opens fraud strategy and adds extrinsic requirement `R-014` so cap declines stay distinct from fraud declines and never suppress a fraud rule. Mapping links the shared enforcement feature `F-02` to capability need `CAP-01` and the authorisation decisioning platform (`DEP-004`). A plain cap fits as is, while merchant category exemptions (`R-007`) are unclear.
4. **Propagate and ask.** When candidate `SOL-C` is edited to use a conversational assistant, code marks its profile row stale and opens model governance for `SOL-C` alone. To settle `R-007`, commitment point 1 checks and sends a short ask (`A-011`) to the authorisation platform's product owner.
5. **Pull a lever and decide.** If exemptions must wait for the platform's next planning cycle, the owner pulls scope lever `LEV-02` to defer `R-007` to a second release. Commitment point 2 checks the links, and decision `D-006` records the choice of `SOL-A` with the cap alone at first release, resting on confirmed fit `DEP-004` and assumed step-up verification constraint `CON-02`.

## How it works

### One shared record

There is one record per change. Each part is a set of small items with stable ids that link to one another. Moves read the record directly rather than reading another move's prose summary. In one study, a five-stage chain in which each stage saw only the previous stage's prose fell from 90.7% to 22.5% accuracy (independent; [Ao et al.](../../research/sources/arxiv-ao-reliability-limits-multi-agent-planning.md)). Writing to a shared record once and re-reading it avoids that loss ([handoff synthesis](../research-agent-handoff-models/01-synthesis.md)).

| Part | ID | Contains | Links |
|---|---|---|---|
| Intent brief | `INT` | Problem, core change, outcome, measure, broader goals | Every requirement serves a part of it |
| Change profile | `PRF` | Screening facets for the intent and each solution | Opens obligation domains; produces extrinsic `R` |
| Requirements register | `R-nnn` | One checkable statement each, intrinsic or extrinsic | Serves `INT`; covered by `F`; cites obligation |
| Open questions and asks | `Q-nn`, `A-nnn` | Unknowns, and asks sent outside to settle them | About any item; an ask goes to a named owner |
| Solution options | `SOL-x` | Candidate ways to deliver | Made of `F` |
| Feature map | `F-nn` | Behaviours, shared or specific to a solution | Part of `SOL`; covers `R`; needs `CAP` |
| Capability needs | `CAP-nn` | What the organisation must be able to do, in neutral terms | Needed by `F`; met by `DEP` |
| Dependency map | `DEP-nnn` | Need by provider, with fit, route, owner and terms | Meets `CAP`; cites a knowledge-base claim, status and date |
| Constraint register | `CON-nn` | Fixed limits, and choices the owner has pinned | Limits `F`, `SOL`, `R` |
| Scope levers | `LEV-nn` | Ways to trade scope for feasibility, each priced | Changes `R`, `F`, `DEP` |
| Decision record | `D-nnn` | A choice, its reasons and what it rests on | Cites `OPT` and `LEV`; chooses `SOL` |
| Delivery plan | `PLN`, `M-nn` | Slices, milestones, the chain that sets the date | Rests on `DEP` and `D` |

Four parts are **views**, computed from the record and never written by hand: coverage (which requirements each solution meets), the could-not-find list, the options picture `OPT` and the readiness view. The delivery package `PKG` is a generated export. `R`, `Q`, `A` and `D` reuse the prefixes in the [context-layer model, section 1.5](../define-shaping-and-dependency-agents/03-context-layer-model.md); the other prefixes extend them. The record in detail gives the full specification for every part.

#### Three marks on every item

Every item has three marks, kept separate from its lifecycle state.

| Mark | Values | What it tells the reader |
|---|---|---|
| Basis | **Stated** by a person · **sourced** from a document (with link and date) or knowledge-base claim (with id, status and date) · **inferred** by the agent from listed items | Where the item came from |
| Confirmation | Unconfirmed · confirmed by a named person on a date | Whether someone with the right to say so has agreed |
| Freshness | Current · stale, naming the change that made it so | Whether something it depends on has moved since |

A script can check that a confirmation names a person and a date. It cannot check that the person had the authority to confirm. The person states their authority on the record, and reviewers audit a sample. The same split between script checks and sampled human review applies wherever someone states they have the right to decide, pull a lever or verify.

#### Seven links checked by script

Links run both ways. A requirement can wait for a feature, or a feature can wait for a requirement. Missing links appear in the readiness view so the agent can offer to fill them. Seven links are checked by script.

1. Every requirement serves a part of the intent.
2. Every feature covers at least one requirement, and every requirement in scope is covered in each live solution or shown as a gap.
3. Every feature has a capability need, or states "needs nothing outside the team".
4. Every capability need has a dependency row or a build row.
5. Every dependency row cites a source, or appears on the could-not-find list.
6. Every decision cites what it rests on.
7. Every exported requirement keeps its id.

### How the agent works the record

#### The stance

The agent acts as a sharp analyst and coach. It reads before it asks. It asks one question at a time, offering a guess with each question. It challenges unsupported claims, drafts routine parts, and leaves the core thinking and final choices to the owner. It never refuses to explore a solution because requirements are thin, and it never insists on finishing a phase before moving on.

Evidence supports a coaching stance. In one controlled study, the same model helped students learn when prompted to coach and harmed their learning when prompted to give answers ([Bastani et al.](../../research/sources/pnas-bastani-generative-ai-can-harm-learning.md), independent). Checklists help when they change how people work; when people merely tick them off, they make no difference ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 4). None of this has been measured in product work yet.

#### Start anywhere, then back-fill

The owner starts wherever their thinking is. The agent writes what they bring as **stated**, fills in what that implies as **inferred**, and asks the owner to confirm or correct.

| The owner arrives with | Record starts at | The agent back-fills as inferred |
|---|---|---|
| A phrase ("spend controls for parents") | `INT` | Nothing yet; it restates and asks |
| A pinned component ("in the app, on the existing rules engine") | `F`, `DEP`, and a `CON` per pinned choice | Implied solution, capability need behind the platform, requirements covered, and intent behind them |
| A requirements list or draft spec | `R` | What each serves in `INT`; hidden solutions split out |
| A deadline or mandate ("live before the school year"; "must use the identity platform") | `CON` | What the limit rules out, once solutions exist |
| A decision already taken | `D` | What it rests on, marked inferred until confirmed |

The agent back-fills with plain questions, such as: "You chose the app. That implies the parent sets the cap, and does it unaided. Is that the intent?" Inferred items remain marked inferred until a person confirms them, and none passes a commitment point hidden.

#### The readiness view

The readiness view replaces a fixed sequence. It informs the owner without blocking anything.

| Question | What it shows |
|---|---|
| How complete? | Scripted counts of fields set, links in place, domains answered and gaps remaining, paired with the agent's reasoned judgment on whether that is enough for a change of this size |
| How well sourced? | Share of items stated, sourced and inferred, and share confirmed |
| Where does it contradict itself? | Features no requirement needs; requirements no feature covers; changed solutions not re-screened; unsourced dependencies; decisions resting on items that moved |

A sample part-way through spend controls:

| Part | Complete | Sourced | Coherence |
|---|---|---|---|
| Intent | Core and outcome set; no measure | Core stated; outcome inferred from `F-10` | None found |
| Requirements | 9 intrinsic, 6 extrinsic | 4 intrinsic inferred, unconfirmed | `R-007` serves nothing in `INT` |
| Solutions and features | `SOL-A` in full; `SOL-C` a line | `SOL-A` pinned by owner | `SOL-C` never screened |
| Dependencies | 5 rows for `SOL-A` | 2 owners inferred; 1 lead time unknown | `DEP-004` fit stale (`R-007` changed) |

#### Change propagation

When an item changes, code marks linked items **stale** upstream and downstream. Stale means "look again". The agent then uses judgment to re-check each stale item and clear or revise it.

| What changes | What code marks stale |
|---|---|
| Core change or outcome | Every requirement serving it; the measure; any decision |
| Requirement | Features covering it; their fit calls; coverage |
| Solution added, or mechanism or channel changed | Solution-scoped profile rows (flagging obligations for re-screen); its features |
| Feature | Its capability needs and dependency rows; coverage |
| Dependency fit, terms or cited knowledge-base claim | Constraints, options picture, and plan milestones resting on it |
| Constraint found during mapping | Upstream requirement it limits (marked contested); solutions it rules out |
| Lever pulled | Every requirement, feature and dependency it touches |
| Decision | The plan and any package |

For instance, if `SOL-C` changes to use a conversational assistant, code marks its profile rows stale and flags model governance for re-screening on `SOL-C`.

#### Choosing the next move

The agent proposes one to three high-value next moves with reasons, without pushing for unneeded completeness. The owner chooses what to do next.

| What makes a move valuable | Example |
|---|---|
| It could end or reshape the idea cheaply | Ask early: "Is a parent-set cap a change to the credit line?" |
| It unblocks the owner's target commitment | Owner wants a decision next week: confirm what the decision rests on |
| Many other items depend on it | A shared feature every solution uses, or the core change |
| Other items rely on it while it is still inferred | A back-filled requirement on which three dependency rows depend |
| The answer has a long wait | A platform that takes requests once a quarter |

### Three commitment points

Hard checks run only where something leaves the session: an ask takes an owner's time, a decision enters the organisation's record, or a package starts a build. Each check runs a script over the links and verifies a short list of rules before the action, blocking on failure. Everywhere else, critique is advisory.

Guarantees belong in code while judgment belongs in prompts. Shopify states the same rule from running agents at scale ([River remediation](../../research/sources/shopify-engineering-river-vulnerability-remediation.md), first-party), and research shows a check acts as a hard check only when it runs before the action and blocks on failure ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 3).

On inferred items, these checks follow the lean in open question 1 below: a decision may accept named assumptions, while an ask or package never treats an inference as settled.

| Commitment point | Why here | Links checked | Must be true |
|---|---|---|---|
| **1. An ask goes to an owner** | Takes time from someone with nothing to gain from the change yet | Lists the items it is about, and those items are current | Not already answered in the record or knowledge base. Smallest question. States what was read first, plus what changes on yes and on no. Addressee comes from a verified owner record, or is flagged as an ownership guess ([knowledge bases, section 4.3](02-capability-knowledge-bases.md)). Sent by a person. |
| **2. A decision is recorded** | Others build on it and later teams rely on it | Every cited option exists; cited `OPT` snapshot is current | Everything it rests on is confirmed, or listed as an owner-accepted assumption. Every in-scope requirement is covered in the chosen solution, or waived by a named person. No pulled lever removes an applicable obligation. Decider is named. |
| **3. The package goes to delivery** | Engineers and coding agents act on it literally | Every exported requirement keeps its id, fit criterion and link to `INT` | Nothing inferred or stale is exported as settled. Open items export as open with an owner. Blocked tasks name what blocks them. The build tool's validator passes. Ratified by someone other than the shaper (checked by script). |

### Open questions

| # | Question | Options | Lean, and what would change it |
|---|---|---|---|
| 1 | **How strict are commitment points on inferred items?** | (a) Confirm everything first. (b) Allow named assumptions at a decision; asks and packages show guesses or export as open. (c) Allow named assumptions anywhere. | (b). A decision can state its assumptions honestly, while hidden guesses in asks or builds waste others' time. |
| 2 | **How does the agent rank the next move?** | (a) Fixed priority order. (b) Risk first (what could end the idea). (c) Toward the commitment the owner is heading for. | (c), with (b) as tie-break. Revisit if owners rarely state a target commitment. |
| 3 | **How much does each check demand for a small change?** | (a) Same for every change. (b) Tiers set by the change profile. (c) Owner sets the tier. | (b). A shipped PRD reviewer classifies changes first to set review depth ([Uber](../../research/sources/uber-first-pass-prd-reviewer.md), first-party). |
| 4 | **Who writes the quality rubrics?** | (a) Experts up front. (b) The team, by grading past specs and stating why good ones worked. (c) Start from the criteria in The record in detail and revise from graded samples. | (c) moving to (b). Criteria drawn from a team's own graded work hold up best ([synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), section F). |
| 5 | **What is the unit of mapping?** | (a) Feature. (b) Requirement. (c) Feature for mapping; requirement for trace and export. | (c). Platform owners answer about behaviours; coding agents build and test requirements. |
| 6 | **One agent or two over the shared record?** | (a) One agent with every move as a skill. (b) Two: shaping (Shape, Specify, Solve, Decide) and mapping (Map, Plan, asks). (c) One session agent, plus a persistent service tracking asks while they wait. | (c). Controlled studies favour one agent for interdependent reasoning, while asks outlive a session ([handoff synthesis](../research-agent-handoff-models/01-synthesis.md)). |
| 7 | **Which skills are built and evaluated first?** | (a) Rigid ones: screening, catalogue matching, links, readiness view. (b) One judgment move with its rubric, such as Isolate the core. (c) Both. | (c). Rigid parts can be tested on labelled past changes today; one judgment move tests whether rubric grading matches experienced product people, which is unmeasured. |
| 8 | **Which past changes become the fixture?** | (a) Spend controls alone. (b) Real past changes with their actual requirements and dependencies. (c) Both. | (c). Real changes give ground truth for missed items; choosing them requires the project owner. |

## The moves

### How moves are shaped

Each step on the map is a move the agent can make at any time. A move itself blocks nothing; **Checked at** notes which commitment point verifies its output later.

**Rubrics.** Each part of the record has a single quality rubric in The record in detail. The agent uses that rubric in a fresh context to critique drafts, and evals grade against it without turning it into a hard pass/fail gate. Evidence favours a short set of checkable statements judged together: in one review, checklists and overall rating scales showed similar inter-rater reliability (0.81 versus 0.78), while rating scales transferred better across tasks (independent; [Ilgen et al.](../../research/sources/medu-ilgen-checklists-vs-global-rating-scales.md)).

**Skill shape.** Rigidity is set per part of a move rather than per agent ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 1). Most product work relies on judgment, taught through heuristics, challenge questions and worked examples. Four parts are rigid because they are lookup or bookkeeping.

| Rigid part | Where | Why rigid |
|---|---|---|
| Obligation screening | 2.2 | Code loops over every facet and domain so none is skipped; deciding whether a trigger applies remains judgment |
| Catalogue matching | 4.2 | Rigid lookup by capability term where shared vocabulary or anchor cards exist; judgment over search elsewhere; no edge without a source |
| Links and staleness | Every move | Bookkeeping across bidirectional links is too dense to track by hand |
| Export format | 6.2 | The build tool's layout is fixed |

**Context maturity.** In each card, **Draws on** names the context level: enterprise, platform or process ([context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md)). **Day one** assumes scattered documents plus three to five curated anchor platforms and gates. **Destination** assumes owner-verified cards with obligations, lead times and calendars kept as structured data ([staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md)).

### Phase moves

#### Shape

##### 1.1 Capture and restate

| | |
|---|---|
| **Use it when** | An idea arrives in any form, or the record began with a feature or platform choice and lacks a stated idea behind it. |
| **Reads and writes** | Reads owner words, decks, tickets and similar past changes. Writes `INT` restatement, problem and precedents (marked inferred when back-filling). |
| **Draws on** | Enterprise: initiative memory, customer evidence. Day one: search over past specs. Destination: indexed records of past changes. |
| **Good looks like** | See A1 in The record in detail. |
| **Skill shape** | Judgment. Restate before asking and state what was read first. Challenge: "Who has this problem today, and what do they do instead?" |

##### 1.2 Isolate the core

| | |
|---|---|
| **Use it when** | Goals sprawl, a requirement or feature serves no stated aim, or the idea shifts meaning across solutions. |
| **Reads and writes** | Reads `INT` and the owner's full list of hopes. Writes the one-sentence core change, essential components, and parks other goals as "broader, unscrutinised". |
| **Draws on** | Enterprise: direction and appetite. Day one: plans and decks. Destination: agreed goals and measures. |
| **Good looks like** | See A1 in The record in detail. |
| **Skill shape** | Judgment and coaching. Ask without filling in the owner's answer. Challenges: "What else would solve this?" "If you could ship one thing only, which?" |

##### 1.3 Fix the outcome and its measure

| | |
|---|---|
| **Use it when** | Value is still a feeling, or comparing solutions and scope levers needs a yardstick. |
| **Reads and writes** | Reads `INT`, measure definitions and current baselines. Writes one outcome, the measure (definition, source, target) and guardrails. |
| **Draws on** | Enterprise: measure definitions. Day one: dashboards (missing definitions become a `Q`). Destination: governed definitions with current levels. |
| **Good looks like** | See A1 in The record in detail. |
| **Checked at** | Commitment point 2 (confirmed or listed as an assumption) and commitment point 3 (confirmed). |
| **Skill shape** | Judgment on challenges: "Could you actually move this measure?" "What result would tell you it failed?" Rigid check that definition and source fields exist. |

#### Specify

##### 2.1 Derive intrinsic requirements

| | |
|---|---|
| **Use it when** | The intent is firm enough to test solutions against, or features exist without requirements behind them. |
| **Reads and writes** | Reads `INT`, owner requirements, precedents and any `F`. Writes scenarios, intrinsic `R` (each linked to what it serves in `INT`), and `Q` for unanswered probes. |
| **Draws on** | Enterprise: craft standards, initiative memory. Process: customer enquiries and complaints. Day one: past specs. Destination: requirement patterns by change type. |
| **Good looks like** | See A3 in The record in detail. |
| **Skill shape** | Judgment over structured probes. In free-form interviews the best model elicited only 32% of implicit requirements (independent; [ReqElicitGym](../../research/sources/arxiv-jin-reqelicitgym.md)). Walk every scenario to each end state: "What happens when it goes wrong?" |

##### 2.2 Find extrinsic requirements

| | |
|---|---|
| **Use it when** | An intent or solution is unscreened, or a change to a solution, channel, data use or customer group flags `PRF` as stale. |
| **Reads and writes** | Reads `INT`, `SOL`, `F` and obligation references. Writes `PRF`, extrinsic `R` (with source and imposing owner), and "none, because" for closed domains. |
| **Draws on** | Enterprise: rules and reviews. Process: controls. Day one: policy library, review criteria, similar past changes (provisional). Destination: obligations with structured trigger conditions ([knowledge bases](02-capability-knowledge-bases.md)). |
| **Good looks like** | See A2 and A3 in The record in detail. |
| **Checked at** | Commitment point 3: each extrinsic requirement is confirmed by its imposing owner, or exported as open. |
| **Skill shape** | Rigid loop over every screening facet and obligation domain so none is skipped. Judgment on whether triggers apply and how to state each rule as a requirement. |

##### 2.3 Make the set checkable

| | |
|---|---|
| **Use it when** | A decision or package is about to rely on `R`, two requirements conflict, or a line cannot be tested. |
| **Reads and writes** | Reads `R`, writing rules and glossary. Writes one statement and one fit criterion per line; resolves conflicts or raises `Q` or `D`. |
| **Draws on** | Enterprise: craft standards, regulated glossary. Day one: one-page standard and graded examples. Destination: automated checks plus rubric. |
| **Good looks like** | See A3 in The record in detail. |
| **Checked at** | Commitment point 3: every exported requirement has an id and a fit criterion. |
| **Skill shape** | Rigid check for field presence. Judgment on wording and conflict resolution, taught via before-and-after rewrites. |

#### Solve

##### 3.1 Generate candidate solutions

| | |
|---|---|
| **Use it when** | Only one approach is on the table (if the owner brings one, record it as `SOL-A` and ask what else), or a constraint rules a candidate out. |
| **Reads and writes** | Reads `INT`, `R` and existing capabilities. Writes `SOL-x` concept, how it reaches the outcome, and what sets it apart. |
| **Draws on** | Enterprise: enterprise map, initiative memory. Day one: unconfirmed catalogues. Destination: capability vocabulary with providers. |
| **Good looks like** | See A5 in The record in detail. |
| **Skill shape** | Loose judgment with no idea template. Model assistance can narrow idea diversity by 41% (independent; [BCG](../../research/sources/bcg-how-people-create-and-destroy-value-with-gen-ai.md)), so the owner leads ideation while the agent pushes against two defaults: picking the familiar channel and building instead of reusing. |

##### 3.2 Decompose into features

| | |
|---|---|
| **Use it when** | Solutions need comparing or mapping, or the owner starts from a pinned component that must be worked outwards. |
| **Reads and writes** | Reads `SOL` and `R`. Writes `F` (behaviour, shared or solution-specific, requirements covered). Coverage updates automatically as a view. |
| **Draws on** | Enterprise: enterprise map. Day one: precedent feature lists. Destination: feature patterns by change type. |
| **Good looks like** | See A6 in The record in detail. |
| **Checked at** | Commitment points 2 and 3 (coverage links). |
| **Skill shape** | Judgment on splitting behaviours cleanly (keeping solutions under roughly ten moving parts, per the Shape Up heuristic; anecdote; [Singer](../../research/sources/lenny-podcast-ryan-singer-shape-up.md)). Rigid bookkeeping on links. |

#### Map

##### 4.1 Name the capability needs

| | |
|---|---|
| **Use it when** | A feature lacks a neutral statement of what the organisation must do for it, or a named platform needs its underlying need backed out. |
| **Reads and writes** | Reads `F` and fit criteria. Writes `CAP` as a neutral capability statement with volume, speed and freshness parameters. |
| **Draws on** | Enterprise: capability vocabulary. Day one: none shared; move proposes draft terms. Destination: one neutral term per capability. |
| **Good looks like** | See A7 in The record in detail. |
| **Skill shape** | Light judgment. Prompt: "What would have to be true of any provider?" |

##### 4.2 Match providers

| | |
|---|---|
| **Use it when** | A capability need has no provider, or an owner-named platform must be checked alongside alternatives. |
| **Reads and writes** | Reads `CAP`, `PRF`, catalogue and cards. Writes `DEP` rows (candidate providers, could or must consume, owned or unowned, sourced or inferred owner) or a build row. |
| **Draws on** | Enterprise: enterprise map and mandates. Platform: ownership. Day one: anchor cards, past tickets, unconfirmed catalogues (half of engineers do not strongly trust their system of record; vendor survey; [Port](../../research/sources/port-state-of-idp-2025-metadata-trust.md)). Destination: owner-verified cards with expiry. |
| **Good looks like** | See A8 in The record in detail. |
| **Checked at** | Commitment point 1, before contacting any owner. |
| **Skill shape** | Rigid term lookup where vocabulary or anchor cards exist; search with judgment elsewhere. Models over-predict dependencies zero-shot (F1 0.29 on specific types; independent; [LEREDD](../../research/sources/arxiv-darif-leredd-requirement-dependencies.md)), so unsourced edges become gap entries rather than guessed links. |

##### 4.3 Test the fit and set the route

| | |
|---|---|
| **Use it when** | A provider is matched without a fit check, or a changed requirement or card marks fit stale. |
| **Reads and writes** | Reads `DEP`, requirement fit criteria, card limits and owner answers. Writes fit status (with source and date), delivery route (consume as is, configure, modify owned app, request change to unowned platform, build), and `CON` for fixed limits. |
| **Draws on** | Platform: capabilities, limits, consumer rules. Day one: published docs, often dated, leaving many fits "unclear". Destination: requirement-level limits confirmed by owners. |
| **Good looks like** | See A8 and A9 in The record in detail. |
| **Checked at** | Commitment point 1 when an "unclear" fit turns into an ask. |
| **Skill shape** | Judgment comparing requirement criteria against platform limits ("What is the hardest thing this requirement asks the platform to do?"). Rigid checks on status, source and date fields. |

##### 4.4 Read the terms

| | |
|---|---|
| **Use it when** | Dependence on an unowned platform or process looks likely, or solutions are about to be compared on date and effort. |
| **Reads and writes** | Reads `DEP`, intake pages, past tickets and calendars. Writes consumer rules, contribution model, intake route, lead time (tagged measured, estimated or unknown) and gap entries. |
| **Draws on** | Platform: onboarding and change intake. Process: triggers and readiness. Day one: intake pages and ticket history, with estimated lead times since organisations rarely publish measured ones ([challenges](../research-dependency-agent/02-challenges.md)). Destination: contract-style intake and measured lead times. |
| **Good looks like** | See A8 and A10 in The record in detail. |
| **Skill shape** | Fixed checklist of fields per provider; judgment when reading historical tickets. |

#### Decide

##### 5.1 Assemble the options picture

| | |
|---|---|
| **Use it when** | The owner wants to compare options at any stage, however thin the record. Regenerated on demand as a view. |
| **Reads and writes** | Reads `SOL`, `F`, coverage, `DEP`, `CON` and gaps. Writes `OPT` comparison columns and candidate `LEV` items. |
| **Draws on** | Enterprise: decision heuristics. Platform: calendars. Day one: estimated dates. Destination: dates computed from calendar data. |
| **Good looks like** | See A12 in The record in detail. |
| **Checked at** | Commitment point 2 (the cited `OPT` snapshot must be current). |
| **Skill shape** | Scripted assembly from record links; judgment in highlighting key risks and candidate scope levers. |

##### 5.2 Pull scope levers

| | |
|---|---|
| **Use it when** | A constraint, wait or cost blocks progress, or the owner asks "what if we dropped that?" |
| **Reads and writes** | Reads `OPT`, `LEV` and owner input. Writes lever effects (what changes, what drops, cost to the outcome measure, whether pulled and by whom). Code marks affected items stale. |
| **Draws on** | Enterprise: decision heuristics, appetite. Day one: effects reasoned from links. Destination: effects computed from cards and calendars. |
| **Good looks like** | See A11 in The record in detail. |
| **Checked at** | Commitment point 2: no pulled lever drops an applicable obligation, and the puller is named (authority stated on the record and audited on a sample). |
| **Skill shape** | Judgment and coaching. The agent prices each lever; a person decides whether to pull it. Prompts: "What does the customer lose?" "Is this still the idea?" |

##### 5.3 Choose and record

| | |
|---|---|
| **Use it when** | The owner is ready to choose, or has already chosen and needs the decision and its inferred basis recorded. |
| **Reads and writes** | Reads `OPT` after lever pulls and the owner's choice. Writes `D` (choice, options compared, trade-offs, what was set aside and why, decider, named assumptions). |
| **Draws on** | Enterprise: decision heuristics, initiative memory. Day one: manual records. Destination: indexed decisions readable by future changes. |
| **Good looks like** | See A13 in The record in detail. |
| **Checked at** | Commitment point 2, before recording `D`. |
| **Skill shape** | Human decision. Rigid form and commitment check; the agent highlights every unconfirmed inference the choice rests on. |

#### Plan

##### 6.1 Sequence the plan

| | |
|---|---|
| **Use it when** | A decision exists, or the owner wants to see what sets the date for a candidate option before deciding. |
| **Reads and writes** | Reads `D`, `DEP`, `CON` and calendars. Writes `PLN` slices, milestones, critical-path chain, and ready versus blocked work. |
| **Draws on** | Platform: release calendars and planning cycles. Process: operational readiness. Day one: wiki calendars. Destination: calendars and lead times as data. |
| **Good looks like** | See A14 in The record in detail. |
| **Checked at** | Commitment point 3, for the first slice. |
| **Skill shape** | Rigid computation of the date-setting chain from dependency links; judgment on slicing. |

##### 6.2 Package and hand off

| | |
|---|---|
| **Use it when** | A slice is ready for engineers or coding agents, or at any point as a dry run to see what a build package still lacks. |
| **Reads and writes** | Reads `R`, `F`, `DEP`, `D` and `PLN` for the slice, plus the build tool's template. Writes `PKG`. |
| **Draws on** | Enterprise: definition of ready, standing obligations. Day one: single build-tool adapter. Destination: obligations generated directly into repository rules ([SDD compatibility](../define-shaping-and-dependency-agents/09-sdd-compatibility.md)). |
| **Good looks like** | See A15 in The record in detail. |
| **Checked at** | Commitment point 3, before hand-off. |
| **Skill shape** | Rigid throughout: exported by script and validated by the build tool's check. |

### Moves that belong to no phase

| Move | Use it when | Skill shape and checks |
|---|---|---|
| **Back-fill** | An item enters the record with nothing upstream of it | Judgment: infer upstream items, mark them inferred, and ask one question at a time with a guess. Good looks like: see the target part in The record in detail. |
| **Ask an owner** | An important item is inferred, unclear or disputed and only an outside owner can settle it | Judgment in wording the smallest question. Checked at **commitment point 1** before sending. Good looks like: see A4 in The record in detail. |
| **Critique** | Before any commitment point, or when the owner asks "is this any good?" | Advisory review in a fresh context against the part's rubric in The record in detail; the drafter never grades its own work in the same context. |
| **Re-check what is stale** | Change propagation has marked items stale | Judgment per item to clear the mark or revise the content. Good looks like: see the target part in The record in detail. |
| **Write back** | Work uncovered an answer, a corrected owner or a measured wait missing from the knowledge base | Agent proposes the card update; the card's owner confirms it ([knowledge bases](02-capability-knowledge-bases.md)). |

## The record in detail

### Shared rules and evaluation

**Lifecycle states versus marks.** Every part below has its own lifecycle states. States do not prescribe an order of entry: a decision can be recorded first, or a feature pinned before any requirement exists. States track where an item stands in its lifecycle, while the three marks (basis, confirmation, freshness; see How it works) track provenance, agreement and currency across every part. Where authority is required (confirming an item, pulling a lever, recording a decision, verifying a claim), scripts check that a named person and date are recorded, while human reviewers audit a sample to verify that the person held the right role.

**Three graders.** Evaluation combines three graders against a **fixture of replayed past changes** labelled with the requirements and dependencies they actually encountered, weighting late surprises highest ([staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0).

| Grader | Good for | Limits |
|---|---|---|
| **Script** | Field presence, link integrity, marks, counts | Cannot judge whether content is true or sensible |
| **Model grader** (fresh context, rubric, reference answer where available) | Wording clarity, neutrality, whether a claim follows from its source | Must be calibrated against experienced product people on a sample; agreement is not yet measured |
| **People** (intent owner, imposing owner, platform owner, senior reviewer) | Truth, authority, product judgment | Scarce; reserved for commitment points and sampled audits |

---

### Parts A1 to A16

#### A1. Intent brief `INT`

| | |
|---|---|
| **Structure** | One page per change: restatement; problem or opportunity; one-sentence core change; essential components; one outcome; measure (definition, source, target); guardrails; broader goals; precedents. Marks per field. Requirements link to the field they serve. |
| **Inferred and stale** | Fields back-filled from a solution show `inferred from SOL-x` until owner-confirmed. Editing the core or outcome marks serving requirements, the measure and any decision stale. |
| **States** | Empty → drafted → ratified by a second person (required before `PKG`). Reopened if the core changes. |
| **Good** | Owner says "yes, that is it" after few corrections. Problem stated apart from any solution (solutions mentioned are labelled as such). Stranger could disagree with the core sentence. Each essential component passes the removal test (without it, the idea is gone). Broader goals parked with no requirements drawn from them. One world-change outcome with a measure the owner can move within a time they will wait. Fresh reader can restate the brief. Agent asked nothing already answered in the record or knowledge base. |
| **Script checks** | Required fields present; measure has definition and source; inferred fields cite their source item. |
| **Eval** | Model grader against rubric on fixture briefs, calibrated by senior product reviewers on a sample. Fresh-reader restatement gap scored by owner. Coaching check: whether owner answers shifted during shaping. |
| **Must catch** | Fluent brief saying nothing; solution disguised as a problem; unmovable or unreadable measure; agent answers passing as the owner's. |
| **Sample** | Core: "The primary cardholder sets a spending cap on an authorised user's card." Outcome, inferred from `F-10`: "Parents keep the card in the teen's hands and stay in control." |

#### A2. Change profile `PRF`

| | |
|---|---|
| **Structure** | One row per screening facet (the ten in [structured inquiry](../define-shaping-and-dependency-agents/02-structured-inquiry.md), section 2): facet; answer (`yes`, `no, because`, `unknown`); scope (intent or named `SOL-x`); evidence; domains opened (linked to obligation references and resulting extrinsic `R`). |
| **Inferred and stale** | Answers inferred from `INT` until confirmed. Solution-scoped rows go stale whenever that solution changes. |
| **States** | Unscreened → screened (re-screened when stale). |
| **Good** | Every facet and domain answered; every "no" gives a reason; solution-dependent facets answered per solution; unknowns raised as `Q`; nothing invented. |
| **Script checks** | All ten facets answered; every opened domain has at least one `R` or a "none, because"; no row older than the solution it describes. |
| **Eval** | Per-domain classification against the fixture labelled by imposing owners, tracking false negatives (missed domains, weighted heavier) and false positives (needless reviews). |
| **Must catch** | Unanswered facets; invented "no" reasons; stale profile after a solution edit; over-opening domains. |
| **Sample** | "Uses a model to decide or converse. `SOL-A`: no, because the app screen is a form. `SOL-C`: yes. Opens model governance for `SOL-C` only." |

#### A3. Requirements register `R-nnn`

| | |
|---|---|
| **Structure** | One checkable statement per line: statement; origin (intrinsic or extrinsic); source class; source and imposing owner; fit criterion; `INT` field served; scope (all solutions or one); status. Links to `INT`, covering `F`, limiting `CON`, and obligation reference. |
| **Inferred and stale** | Back-filled lines are inferred until owner-confirmed. Obligation-derived lines are sourced and unconfirmed until the imposing owner agrees. Stale when the linked `INT` field, obligation reference or scoped solution changes. |
| **States** | Proposed → accepted → checkable → exported (or contested, deferred, dropped, citing the `LEV` or `D`). |
| **Good** | Serves a stated part of `INT` (or flagged to cut). One statement and one testable fit criterion per line. Covers refusals, failures and misuse. Omits channel and platform (pinned choices live in `CON`). Extrinsic lines cite the standard and imposing owner so the owner can tell what they brought from what rules added; nothing invented. Vague terms defined or raised as `Q`. Set is free of contradictions and usable by a coding agent without translation. |
| **Script checks** | Required fields and links; extrinsic lines cite a source; exported lines have ids and fit criteria. |
| **Eval** | Recall and precision against fixture as-delivered requirements by source class (late findings weighted). Model grader on wording; seeded conflict detection; share turned directly into tests by a coding agent without edits. |
| **Must catch** | Missed or invented obligations; solutions smuggled into requirements; untestable criteria; gold-plating serving nothing. |
| **Sample** | `R-014`, extrinsic, sourced, unconfirmed: "A decline caused by the cap is recorded as distinct from a fraud decline, and the cap never suppresses a fraud rule. Imposed by: fraud strategy owner." |

#### A4. Open questions and asks `Q-nn`, `A-nnn`

| | |
|---|---|
| **Structure** | `Q`: unknown, linked items, what it blocks, owner. When sent outside, becomes `A` adding: role-based addressee from an owner record; what was read first; what changes on yes and on no; human sender and date; answer; where written back. One ask per owner per topic. |
| **Inferred and stale** | Addressee is sourced or inferred. An answer confirms the linked items with the respondent as basis. Edits to linked items mark unsent or unanswered asks stale. |
| **States** | `Q`: open → answered or dropped. `A`: drafted → checked → sent → answered, redirected or unanswered → written back. |
| **Good** | Answerable in one minute; evidence attached; yes/no consequences stated; not already answered in the record or knowledge base. |
| **Script checks** | Commitment point 1 checks: current links, read-first list, yes/no consequences, verified addressee (or guess flag), human sender, no existing verified answer. |
| **Eval** | Weekly owner grading on clarity, necessity and routing; response time and redirect rate; share already answered in the knowledge base (target near zero); write-back rate. |
| **Must catch** | Asking known facts; wrong owner; bundled multi-question messages; asks for set-aside solutions; answers never written back. |
| **Sample** | `A-011` to the authorisation platform's product owner: "Can a per-card rule exempt merchant categories today? We read the rules guide, dated last year, which is silent. If yes, exemptions ship at launch. If no, they wait for your next planning cycle." |

#### A5. Solution options `SOL-x`

| | |
|---|---|
| **Structure** | One concept per candidate: one-line concept; mechanism and channel; how it reaches the outcome; what sets it apart; origin (owner, agent, existing); state. Links to `F` and `PRF`. |
| **Inferred and stale** | Solutions implied by a pinned feature start inferred. Flagged whenever edited after screening. |
| **States** | Candidate → screened → compared → chosen, or set aside with a permanent reason. |
| **Good** | Candidates differ in mechanism or channel; reach the outcome; reuse of existing capabilities was actively checked and recorded; owner's favourite argued against fairly once; honest about broken requirements. |
| **Script checks** | Valid state; set-aside reason present; at least one `F`; re-screen flag accurate. |
| **Eval** | Product leads rate distinctness and plausibility on a sample; pairwise model check on mechanism overlap; whether the shipped (or a better) option appeared on fixture replays; cross-intent check against look-alike portfolios. |
| **Must catch** | Three rewordings of one idea; anchoring on the first thought; homogeneous option sets; ignoring reuse. |
| **Sample** | `SOL-B`, agent-proposed: "A call-centre agent sets the cap on request. Reaches parents who do not use the app. Opens caller authentication and agent training." |

#### A6. Feature map `F-nn`, with coverage

| | |
|---|---|
| **Structure** | One behaviour buildable by one team and answerable by one platform owner: name; behaviour; parent `SOL-x` list (multiple means shared); covered `R` list; building team; pinned flag. Coverage view computes `R` by `SOL` as met, partly met or not met. |
| **Inferred and stale** | Pinned features are stated; proposed ones are inferred until settled. Stale when a covered `R` or parent `SOL` changes. |
| **States** | Proposed → settled → mapped → in a slice → exported (or cut). |
| **Good** | Every feature covers at least one requirement (unlinked features surface a missing requirement or get cut); shared features appear once; split follows team ownership; each solution stays small enough to hold in mind (roughly under ten moving parts; anecdote; [Singer](../../research/sources/lenny-podcast-ryan-singer-shape-up.md)); coverage gaps visible. |
| **Script checks** | Every `F` covers an `R` (or is flagged); every in-scope `R` is covered in each live `SOL` or shown as a gap. |
| **Eval** | Scripted link checks; granularity compared with actual fixture breakdowns; model grader checks sampled coverage claims against fit criteria. |
| **Must catch** | Orphan features; false coverage claims; duplicated shared features; features too coarse to map. |
| **Sample** | `F-02`, shared by `SOL-A`, `SOL-B` and `SOL-C`: "Enforce the cap at authorisation. Covers `R-003`, `R-014`." `F-10`, `SOL-A` only, pinned: "Cap settings screen in the app." |

#### A7. Capability needs `CAP-nn`

| | |
|---|---|
| **Structure** | Neutral statement of what the organisation must be able to do; volume, speed and freshness; kind (software or process); needing `F` list; matched knowledge-base term. |
| **Inferred and stale** | Inferred from `F` (needs backed out from an owner-named platform stay inferred until the owner confirms the underlying need). Stale when `F` changes. |
| **States** | Drafted → matched to a term → provided, or unprovided (build row or gap). |
| **Good** | Names no platform, catalogue entry or acronym; includes operational process needs alongside software; specific enough for a provider to answer yes or no. |
| **Script checks** | Linked to `F`; every `F` links to a `CAP` or states "needs nothing outside the team". |
| **Eval** | Model grader checks platform neutrality and answerability; vocabulary match rate; recall against actual integrations on the fixture. |
| **Must catch** | Platform names smuggled into needs; omitted process capabilities (such as servicing or training); vague needs. |
| **Sample** | `CAP-01`: "Evaluate a per-card rule on every purchase, inside the authorisation time budget. Needed by `F-02`." |

#### A8. Dependency map `DEP-nnn`

| | |
|---|---|
| **Structure** | One row per need and provider: `F`; `CAP`; provider card; owned or unowned; class (build, grant, decide, fund, align in time, tell; [dependency taxonomy](../research-dependency-agent/09-dependency-taxonomy.md)); could or must consume; fit status (with cited card claim, status and date); route; owner; terms (consumer rules, contribution model, intake route, lead time with basis). |
| **Inferred and stale** | Marked per field: card-read fits are sourced (inheriting the claim's trust status); ticket-read owners are inferred; owner replies confirm. Stale when `R`, `F` or the cited claim changes. |
| **States** | Open → resolved (route agreed), could-not-find, or disputed. |
| **Good** | Every edge cites a source or is on the could-not-find list; mandates cite their standard; overlapping providers both listed; no "just in case" rows. Fit compares requirement criteria against dated platform limits; "unclear" states what settles it and who answers. Every unowned provider shows a contribution model or gap entry, and every lead time states measured, estimated or unknown. |
| **Script checks** | Source or gap on every row; status, date and lead-time basis populated; mandates cite a standard. |
| **Eval** | Precision and recall by class against fixture dependencies (late findings weighted; typing links is harder than detecting them, F1 0.64 versus 0.95; independent; [Lüders et al.](../../research/sources/arxiv-luders-automated-detection-typed-links.md)). Platform owners grade sampled fit calls; estimated waits compared with later actual waits. |
| **Must catch** | Invented edges; missed non-build edges (decide, fund, tell); stale brochure claims read as fit; acting on inferred owners. |
| **Sample** | `DEP-004`: "`F-02` needs `CAP-01`. Provider: authorisation decisioning platform, unowned, must consume. Fit: cap supported as is (sourced); category exemptions unclear. Owner inferred from the last three tickets. Lead time unknown." |

#### A9. Constraint register `CON-nn`

| | |
|---|---|
| **Structure** | The limit; imposer (provider, obligation or intent owner); source; movability (`no`, `by exception`, `by platform change`); affected items (`R`, `SOL`, `F`). Owner-pinned choices enter here with the owner as source. |
| **Inferred and stale** | Sourced from card claims or stated in answers. Immovable constraints cited by a decision must be confirmed by the imposer or listed as an assumption. Stale when the source claim changes. |
| **States** | Suspected → in force → lifted or expired. |
| **Good** | Names who imposes it and why; links every affected item; honest about movability; separates hard limits from preferences. |
| **Script checks** | Imposer, source and affected links present; confirmed or flagged as an assumption if cited by `D`. |
| **Eval** | Recall against late-hit limits in the fixture; owner grading on movability samples; false-constraint rate (limits that proved negotiable). |
| **Must catch** | Preferences logged as immovable; unlinked constraints; missed constraints that invalidate the chosen solution. |
| **Sample** | `CON-02`, sourced, unconfirmed: "Any change to a card control requires step-up identity verification on the identity platform. The flow does not vary by feature. Affects `F-10`, `F-20`, `F-30`." `CON-05`, stated by owner: "Delivered in the mobile app." |

#### A10. Could-not-find list

| | |
|---|---|
| **Structure** | Computed view over could-not-find and disputed fields: what was sought; target item; search trail; gap kind (no card, missing field, conflict, stale, unknown owner, unmeasured lead time); suggested ask. Exported to owners and written back to the knowledge base as gap entries. |
| **Inferred and stale** | The search trail serves as its own evidence; closes when an answer writes back. |
| **States** | Open → asked → closed, or accepted as unknown. |
| **Good** | Specific enough for an owner to close; includes search trail; grouped by platform; if empty on a first pass, the agent states why. |
| **Script checks** | Every unsourced map field appears here with a search trail; none duplicates an existing verified claim. |
| **Eval** | Closure and write-back rates; falling gap rates on repeat changes touching the same platform; ten-minute human search audit on a sample. |
| **Must catch** | Gaps masked by guesses; empty lists from shallow search; listing easily findable facts. |
| **Sample** | "Lead time for a rule change on the authorisation platform. For `DEP-004`. Looked in: intake page, last six tickets, planning deck. Gap: unmeasured." |

#### A11. Scope levers `LEV-nn`

| | |
|---|---|
| **Structure** | Type (defer, soften, narrow who, narrow where, swap route, manual substitute, phase rollout, wait for planned work); items changed; burden removed; cost to the outcome measure; who may pull; pulled status and puller. |
| **Inferred and stale** | Effects remain inferred until touched items are re-checked; pulling marks touched items stale. |
| **States** | Spotted → priced → pulled or declined → effects confirmed. |
| **Good** | Cites specific ids; states honest cost to the outcome measure; preserves the core change; may ease how an obligation is met without ever skipping an applicable obligation. |
| **Script checks** | Cited ids exist; pulled levers name the puller; no pulled lever drops a legal or policy requirement without a recorded exception. |
| **Eval** | Owner ratings on pricing accuracy; recall against actual scope cuts made in the fixture; model check that the core change survives. |
| **Must catch** | Quietly dropping an obligation; unpriced pulls; pulls that gut the core; claiming relief without updating the map. |
| **Sample** | `LEV-02`, defer: "Move `R-007`, category exemptions, to a second release. Removes the open fit question on `DEP-004`. Cost: parents who want fuel and groceries exempt wait." |

#### A12. Options picture `OPT`

| | |
|---|---|
| **Structure** | Generated comparison view with one column per live `SOL` across fixed rows: requirements met; dependency burden by route and class; binding constraints (with paired lever or "none found"); date-setting chain; unknowns; available levers. Cells list ids. Frozen as a snapshot when cited by `D`. |
| **Inferred and stale** | Inherits item marks and displays the share of inferred, unconfirmed and stale items per column. |
| **States** | Live → snapshot → superseded. |
| **Good** | Every difference traces to ids; unknowns sit in plain view; thinly mapped solutions are labelled thin; each binding constraint pairs with a lever or "none found"; fits one screen. |
| **Script checks** | Every cell resolves to ids; all live solutions included; stale items in snapshots flagged. |
| **Eval** | Sampled human check of snapshots against the record; post-delivery comparison of predicted dates and constraints against outcomes. |
| **Must catch** | Estimates presented as firm dates; hidden unknowns; unmapped options looking artificially cheap. |
| **Sample** | "`SOL-A`, cap only: 14 of 15 requirements met; consumes the authorisation platform as is; date set by the app release train. `SOL-C`: thinly mapped, 3 rows, all inferred." |

#### A13. Decision record `D-nnn`

| | |
|---|---|
| **Structure** | Question; linked options; chosen option; reasons; accepted trade-offs; supporting ids with named assumptions; set-aside options and why; decider and stated authority; reversibility. Used for interim and final choices alike. |
| **Inferred and stale** | Pre-existing decisions enter stated with inferred supporting items. Flagged "decided on a basis that has moved" whenever a supporting item changes. |
| **States** | Proposed → checked → recorded → superseded or reopened. |
| **Good** | An absent reader can reconstruct what was chosen, why and what was given up; delivers the core change and can move the measure; lists all assumptions explicitly. |
| **Script checks** | Commitment point 2 checks: current resolving links; supporting items confirmed or listed as accepted assumptions; in-scope requirements covered or waived by a named person; named decider; current `OPT` snapshot attached. |
| **Eval** | Absent-reader reconstruction test scored against the owner's account; reopen frequency and causes over time. |
| **Must catch** | Unnoticed inferred bases; missing alternatives; unauthorised deciders; retrofitted rationale. |
| **Sample** | `D-006`: "Choose `SOL-A` with the cap alone at first release. Rests on `DEP-004` fit (confirmed) and `CON-02` (assumed). `SOL-C` set aside: it adds a model review and no gain in the outcome." |

#### A14. Delivery plan `PLN`, `M-nn`

| | |
|---|---|
| **Structure** | Feature slices; milestones linked to `DEP` rows or `D`; date-setting critical chain; last safe input dates; ready versus blocked tasks. Every date tagged measured, estimated or assumed. |
| **Inferred and stale** | Date bases inherited from `DEP` terms. Stale when a linked `DEP`, `CON` or `D` changes. |
| **States** | Sketched (any candidate, any time) → decision-backed → first slice ready → revised. |
| **Good** | Date-setting chain is explicit; every milestone cites a `DEP` row or is tagged assumed; no ready work depends on unresolved items; first slice can move the outcome measure; date bases stated honestly. |
| **Script checks** | Milestones linked or tagged assumed; ready tasks free of unresolved dependencies; critical chain computed from links. |
| **Eval** | Scripted link checks; delivery-lead grading on sampled slicing; planned versus actual dates tracked by slip cause. |
| **Must catch** | Unknown waits turned into firm dates; hidden critical paths; unmeasurable first slices. |
| **Sample** | `M-03`: "Cap live in the app. Rests on `DEP-004` (confirmed) and `DEP-009`, step-up verification (terms estimated from two past requests)." |

#### A15. Delivery package `PKG`

| | |
|---|---|
| **Structure** | Generated slice export in the build team's layout: requirements (id, statement, fit criterion); chosen platforms as constraints; interface contracts; tasks (blocked tasks cite waiting `A-nnn`); readiness statement naming checks and ratifier. Never hand-edited; downstream edits return as proposed record changes. |
| **Inferred and stale** | Nothing inferred or stale exports as settled; open items export as open with an owner. |
| **States** | Dry run → checked → ratified (by non-shaper) → handed off → regenerated on change. |
| **Good** | Coding agent can build and test without manual translation; nothing open hidden; includes only what the build needs ([SDD compatibility](../define-shaping-and-dependency-agents/09-sdd-compatibility.md), properties P1 to P8); regenerates cleanly from the record. |
| **Script checks** | Commitment point 3 checks: build tool validator passes; requirement ids, criteria and `INT` links intact; no settled stale or inferred items; blocked tasks cite asks; ratifier differs from shaper. |
| **Eval** | Share of requirements consumed by coding agents without edits; defects traced to missing or faulty requirements; round-trip regeneration check. |
| **Must catch** | Silently dropped requirements; open items exported as settled; manual drift between package and record. |
| **Sample** | "`R-003` The system SHALL decline a purchase that would take the month's spending on the card above the cap." Task for `R-007` exported as `[BLOCKED: A-011]`. |

#### A16. Readiness view

| | |
|---|---|
| **Structure** | Live computed view showing per part: scripted completeness counts paired with the agent's reasoned sufficiency judgment; basis and confirmation shares; contradictions with ids. Plus failing rules for each commitment point and one to three proposed next moves with reasons. Snapshotted at commitment points. |
| **Inferred and stale** | Reports item marks; has none of its own. |
| **States** | Always live (with commitment-point snapshots). |
| **Good** | Faithful to the record; brief; leads with what matters for the owner's target commitment; proposes moves without nagging for unneeded completeness. |
| **Script checks** | Counts and contradiction queries tested as deterministic code; move ranking evaluated as judgment. |
| **Eval** | Owner acceptance rate of proposed moves; expert grading on sampled move rankings; fixture replay testing whether proposed moves surface late surprises earlier. |
| **Must catch** | Green-looking counts masking hollow prose; nagging on small changes; missed contradictions. |
| **Sample** | "Decision check: 2 of 6 fail. `R-007` serves nothing in the intent. `DEP-004` fit is stale. Suggested: ask the owner whether exemptions are core, because three rows hang on it." |

## Earlier work

Three earlier documents cover the same territory: [the jobs document](../jtbd-context-exercise/06-jobs-document.md), the [canonical activities](../canonical-product-tasks/activities.md), and the two concept briefs ([intent shaping](../define-shaping-and-dependency-agents/05-concept-intent-shaping.md) and [delivery dependency mapping](../define-shaping-and-dependency-agents/06-concept-delivery-dependency-mapping.md)) together with their [structured inquiry](../define-shaping-and-dependency-agents/02-structured-inquiry.md).

**What stays the same.** All six operating rules from the definition set still apply: read before asking; include nothing without a source or tag; treat claims as provisional until verified; let the agent propose while a person decides; verify through real asks; write answers back to the knowledge base. The record's three marks enforce the second and third rules directly.

**What changes.** Earlier drafts noted that product tasks loop and leaned toward interleaving shaping with mapping. Here there is no fixed order to interleave: owners enter anywhere on the shared record. Hard gates drop away except at the three external commitment points. Candidate concepts, which the jobs document placed ahead of shaping, can arrive at any point. Features (`F-nn`) become the explicit middle unit linking requirements to capability dependencies.

**What remains outside.** Post-decision delivery agreements with platform owners and post-launch outcome learning sit outside both the map and the record for now.

### Move mapping

Job numbers refer to [the jobs document](../jtbd-context-exercise/06-jobs-document.md). Activity bands run from 1 (runs itself) to 5 (human judgment).

| Move | Jobs document | Canonical activity (band) | Definition set |
|---|---|---|---|
| 1.1 Capture and restate | 3.1, 3.2 | 2.2 Check what the organisation already knows (1) | 05 steps 1, 2; inquiry stage 0 |
| 1.2 Isolate the core | 1.1, 3.8 | 3.2 Write the statement of intent (4) | 05 step 4 |
| 1.3 Fix the outcome and its measure | 1.1, 3.3, 3.9 | 3.1 Form the hypothesis (5); 3.5 Define success and guardrails (3) | 05 steps 1, 4 |
| 2.1 Derive intrinsic requirements | 4.1 to 4.3, 4.5 | 3.2 (4) | 05 step 5; inquiry stage 1 |
| 2.2 Find extrinsic requirements | 3.7, 4.4 | 3.3 Attach the standing rules (1); 3.4 Classify the change by risk (3) | 05 steps 3, 5, 7; inquiry stages 0, 1 |
| 2.3 Make the set checkable | 4.6 to 4.8 | 3.5 (3) | 05 step 6; inquiry stage 4 |
| 3.1 Generate candidate solutions | 2.1, 2.3 | 4.1 Choose which answers to explore (4); 4.5 Argue the other side (2) | None (briefs take treatment as given) |
| 3.2 Decompose into features | 3.5 in part | 6.1 Draft the solution design (2) | None (briefs map per requirement) |
| 4.1 to 4.4 Map | 5.1 to 5.9 | 6.3 Discover and map dependencies (2); 6.5 Onboard to platforms (2) | 06 steps 1, 2, 5; inquiry 4.1 to 4.4 |
| Ask an owner | 6.1 to 6.5 | 6.4 Ask each owner the smallest question (3) | 06 step 3; ask record in 03 |
| 5.1 to 5.3 Decide | 4.7, 7.1 to 7.5 | 5.1 Assemble the decision brief (1); 5.2 Make the call (5); 6.2 Settle the design trade-offs (4) | Inquiry 4.3; decision record in 03 |
| 6.1 Sequence the plan | 7.3 | 6.7 Sequence against real calendars (2) | 06 at destination |
| 6.2 Package and hand off | 8.5 | 8.2 Assemble the evidence the rules require (2), in part | 09; inquiry stage 4 |
