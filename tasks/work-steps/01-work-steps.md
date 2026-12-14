# From intent to delivery plan: the map of the work, the record it fills and the moves an agent makes

Date: 2026-12-14. Second draft for review. Written for a team designing the skills behind two enterprise product agents, [intent shaping](../define-shaping-and-dependency-agents/05-concept-intent-shaping.md) and [delivery dependency mapping](../define-shaping-and-dependency-agents/06-concept-delivery-dependency-mapping.md), in a large, matrixed, platform-centric, regulated organisation. The organisation is never named. The running example is fictional: a card issuer wants to let a parent cap a child's card spending.

Coding is already scaling, and intent can scale with it. The work between an idea and a build-ready package is analytical and creative at once, and no two owners do it in the same order. One arrives with a phrase. Another has already chosen the channel and the platform and needs the reasoning filled in behind the choice.

So this document describes three things. It does not describe a process.

- a **map** of the work: six phases and seventeen steps, each a place the work can be (section 1);
- a **record** the work fills: one shared, living set of linked parts, any of which can be filled first (section 2);
- the **moves** an agent makes on that record, when the owner asks or when the agent sees a gap (sections 3 and 4).

The agent is a sharp analyst and coach who keeps the record consistent. It works by judgment. There are hard checks at only three points, where something leaves the session and cannot be taken back.

Both agents share one goal. They help owners state their intent faster, with less effort and to a higher standard, with fewer requirements and dependencies missed, in a form that spec-driven development can use directly ([overview](../define-shaping-and-dependency-agents/00-overview.md)). Appendix A gives each part of the record its structure, states and evaluation. A companion covers the knowledge bases the moves read: [02-capability-knowledge-bases.md](02-capability-knowledge-bases.md).

## 1. The map of the work

There are six phases and seventeen steps. The numbers label places on the map. They do not set an order.

| # | Phase | Its job | Steps | Part of the record it fills |
|---|---|---|---|---|
| 1 | **Shape** (intent shaping) | Turn an idea into an intent someone could disagree with | 1.1 Capture and restate · 1.2 Isolate the core · 1.3 Fix the outcome and its measure | Intent brief `INT` |
| 2 | **Specify** (requirements development) | State what any solution must satisfy, wanted and imposed | 2.1 Derive intrinsic requirements · 2.2 Find extrinsic requirements · 2.3 Make the set checkable | Requirements register `R-nnn` |
| 3 | **Solve** (solutioning) | Lay out distinct ways to meet the requirements, feature by feature | 3.1 Generate candidate solutions · 3.2 Decompose into features | Solution options `SOL-x` and feature map `F-nn` |
| 4 | **Map** (dependency mapping) | For every feature, find what must be built, consumed or changed, and on whose terms | 4.1 Name the capability needs · 4.2 Match providers · 4.3 Test the fit and set the route · 4.4 Read the terms | Dependency map `DEP-nnn` and constraints `CON-nn` |
| 5 | **Decide** (decisions) | Choose a solution and its scope with the delivery cost in view | 5.1 Assemble the options picture · 5.2 Pull scope levers · 5.3 Choose and record | Decision record `D-nnn` |
| 6 | **Plan** (delivery planning) | Turn the choice into a sequence and a build-ready package | 6.1 Sequence the plan · 6.2 Package and hand off | Delivery plan `PLN` and delivery package `PKG` |

## 2. The record and its links

One record per change. Each part is a set of small items with stable ids, and the items point at each other. Those links let the agent start anywhere, see what is missing and see what a change affects.

| Part | ID | Contains | Links |
|---|---|---|---|
| Intent brief | `INT` | Problem, core change, outcome, measure, broader goals | Every requirement serves a part of it |
| Change profile | `PRF` | The screening facets, answered for the intent and for each solution | Opens obligation domains; produces extrinsic requirements |
| Requirements register | `R-nnn` | One checkable statement each, intrinsic or extrinsic | Serves `INT`; covered by `F`; cites its obligation |
| Open questions and asks | `Q-nn`, `A-nnn` | What is unknown, and what has been sent to someone outside to settle | About any item; an ask goes to a named owner |
| Solution options | `SOL-x` | Candidate ways to deliver | Made of `F` |
| Feature map | `F-nn` | Behaviours, shared or specific to a solution | Part of `SOL`; covers `R`; needs `CAP` |
| Capability needs | `CAP-nn` | What the organisation must be able to do, in neutral terms | Needed by `F`; met by `DEP` |
| Dependency map | `DEP-nnn` | Need by provider: fit, route, owner, terms | Meets `CAP`; cites a knowledge-base claim, with its status and date |
| Constraint register | `CON-nn` | Limits that will not move, and choices the owner has pinned | Limits `F`, `SOL`, `R` |
| Scope levers | `LEV-nn` | Ways to trade scope for feasibility, each priced | Changes `R`, `F`, `DEP` |
| Decision record | `D-nnn` | A choice, its reasons and what it rests on | Cites the options picture and levers; chooses `SOL` |
| Delivery plan | `PLN`, `M-nn` | Slices, milestones, the chain that sets the date | Rests on `DEP` and `D` |

Four things are **views**, computed from the record and never written by hand: coverage (which requirements each solution meets), the could-not-find list, the options picture `OPT` and the readiness view. The delivery package `PKG` is an export. `R`, `Q`, `A` and `D` reuse the record convention in the [context-layer model, section 1.5](../define-shaping-and-dependency-agents/03-context-layer-model.md); the other prefixes extend it.

**Every item has three marks.** Much of the rest of this document relies on them. They are separate from an item's lifecycle state, which Appendix A gives for each part.

| Mark | Values | What it tells the reader |
|---|---|---|
| Basis | **Stated** by a person · **sourced** from a document, with link and date, or from a knowledge-base claim, with the claim's id, status and date · **inferred** by the agent from other items, which it lists | Where the item came from |
| Confirmation | Unconfirmed · confirmed by a named person on a date | Whether someone with the right to say so has agreed |
| Freshness | Current · stale, with the change that made it so | Whether something it depends on has moved since |

A script can check that a confirmation records a named person and a date. It cannot check that the person had the right to confirm. The person states that on the record, and reviewers check it on a sample. The same split applies wherever this document says someone "has the right".

**The links run both ways.** A requirement can be written first and wait for a feature, or the reverse. A missing link is useful information. The readiness view shows it, and the agent offers to fill it. Seven links matter most, and each can be checked by script.

1. Every requirement serves a part of the intent.
2. Every feature covers at least one requirement, and every requirement is covered in each live solution or shown as a gap.
3. Every feature has a capability need, or a stated "needs nothing outside the team".
4. Every capability need has a dependency row or a build row.
5. Every dependency row cites a source, or is on the could-not-find list.
6. Every decision cites what it rests on.
7. Every exported requirement keeps its id.

**Moves read the record itself.** No move works from another move's summary. In one study, a five-stage chain in which each stage saw only the previous stage's prose fell from 90.7% to 22.5% accuracy (independent; [Ao et al.](../../research/sources/arxiv-ao-reliability-limits-multi-agent-planning.md)). Writing to a shared record once and re-reading it often does not lose information that way ([handoff synthesis](../research-agent-handoff-models/01-synthesis.md)).

## 3. How the agent works the record

### 3.1 The stance

A sharp analyst and coach. The agent reads before it asks. It asks one question at a time, each with a guess. It challenges a claim that has nothing behind it. It drafts the routine parts and leaves the important thinking to the owner. It proposes, and a person decides. It never refuses to discuss a solution because the requirements are thin, and it never insists on finishing a phase.

There is some evidence for this stance. In one study the same model helped students learn when it was prompted to coach, and harmed their learning when it was prompted to give answers ([Bastani et al.](../../research/sources/pnas-bastani-generative-ai-can-harm-learning.md), independent). Checklists help when they make people work differently. When people just fill them in, they make no difference ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 4). None of this has been measured in product work yet.

### 3.2 Start anywhere, then back-fill

The owner starts wherever their thinking is. The agent writes that down as stated, then fills in what it implies, marked **inferred**, and asks the owner to confirm or correct.

| The owner arrives with | The record starts at | The agent back-fills, as inferred |
|---|---|---|
| A phrase: "spend controls for parents" | `INT` | Nothing yet. It restates and asks |
| A pinned component: "it's in the app, on the existing rules engine" | `F`, `DEP`, and a `CON` for each pinned choice | The solution those imply, the capability need behind the platform, the requirements the feature would cover, the intent behind them |
| A requirements list or a draft spec | `R` | What each requirement serves in `INT`; requirements that hide a solution, split out |
| A deadline or a mandate: "live before the school year"; "must use the identity platform" | `CON` | What the limit rules out, once solutions exist |
| A decision already taken | `D` | What it rests on, each item marked inferred until confirmed |

The agent back-fills by asking a plain question. "You chose the app. That implies the parent sets the cap, and does it unaided. Is that the intent?" An inferred item is shown as inferred until a person confirms it. No inferred item gets past a commitment point without being shown (section 3.6).

### 3.3 The readiness view

The readiness view takes the place of a fixed sequence. For each part of the record it answers three questions.

| Question | What it shows |
|---|---|
| How complete? | Counts that code can make: fields set, links in place, domains answered, and what is still missing. Whether that is enough for a change of this size is the agent's judgment, given with a reason |
| How well sourced? | The share of items stated, sourced and inferred, and the share confirmed |
| Where does it contradict itself? | A feature no requirement needs. A requirement no feature covers. A solution not re-screened since it changed. A dependency with no source. A decision resting on something that has since moved |

A sample, part-way through spend controls:

| Part | Complete | Sourced | Coherence |
|---|---|---|---|
| Intent | Core and outcome set; no measure | Core stated; outcome inferred from `F-10` | None found |
| Requirements | 9 intrinsic, 6 extrinsic | 4 intrinsic inferred, unconfirmed | `R-007` serves nothing in `INT` |
| Solutions and features | `SOL-A` in full; `SOL-C` a line | `SOL-A` pinned by the owner | `SOL-C` never screened |
| Dependencies | 5 rows for `SOL-A` | 2 owners inferred; 1 lead time unknown | `DEP-004` fit is stale: `R-007` changed |

The view is for information. It does not block anything.

### 3.4 Change propagation

A change marks what it makes stale, up and down the links. Stale means "look again": the agent re-checks the item and clears or revises it. Marking is bookkeeping, done by code. Re-checking is judgment.

| What changes | What it marks stale |
|---|---|
| The core change or the outcome | Every requirement that serves it; the measure; any decision |
| A requirement | The features that cover it; their fit calls; coverage |
| A solution: added, or its mechanism or channel changed | The profile rows that depend on the solution, so its obligations are flagged for re-screening; its features |
| A feature | Its capability needs and dependency rows; coverage |
| A dependency's fit or terms, or the knowledge-base card it cites | Constraints, the options picture, plan milestones that rest on it |
| A constraint found while mapping | Upstream: the requirement it limits, marked contested; the solutions it rules out |
| A lever pulled | Every requirement, feature and dependency it touches |
| A decision | The plan and any package |

For example, if a solution changes to use a conversational assistant, its profile rows go stale and model governance is flagged for re-screening on that solution. Nobody has to remember to do it.

### 3.5 Choosing the next move

The agent proposes the most valuable next move, with its reason. The owner chooses, and may choose something else. Five things make a move valuable.

| Heuristic | Example |
|---|---|
| It could end or reshape the idea cheaply | "Is a parent-set cap a change to the credit line?" Ask before anything is designed |
| It unblocks the commitment the owner is heading for | The owner wants a decision next week: confirm what the decision would rest on |
| Many other items depend on it | A shared feature every solution uses; the core change |
| It is only inferred, yet other items rely on it | A requirement back-filled from a feature, on which three dependency rows depend |
| The answer will take a long time to come | A platform that takes requests once a quarter |

The agent offers one to three moves. It does not push for completeness the change does not need.

### 3.6 Three commitment points

The hard checks are at the three points where something leaves the session. An ask takes up an owner's time, a choice enters the organisation's record, or a build starts. Each check is a script over the links, plus a short list of things that must be true. It runs before the act and blocks it if anything fails. Everywhere else the agent critiques and nothing blocks.

On inferred items, the checks follow the lean in open question 1, which is still open. A decision may rest on assumptions, as long as each one is listed by name and the owner accepts it. An ask and a package may treat nothing inferred as settled: a guessed addressee is shown as a guess, and an open item is exported as open.

| Commitment point | Why here | Links checked | Must be true |
|---|---|---|---|
| **1. An ask goes to an owner** | It takes time from someone who has nothing to gain from the change yet | The ask lists the items it is about, and they are current | The record and the knowledge base do not already answer it. It is the smallest question. It says what was read first, and what changes on a yes and on a no. The addressee comes from a verified owner record, or the ask is sent flagged as a guess about who owns the subject ([knowledge bases, section 4.3](02-capability-knowledge-bases.md)). A person sends it |
| **2. A decision is recorded** | Others will build on it and the next team will read it | Every option cited exists. The options picture cited is current | Each item the decision rests on is confirmed, or listed as an assumption the owner accepts. Every requirement in scope is covered in the chosen solution, or waived by a named person. No lever removes an obligation that applies. The decider is named |
| **3. The package goes to delivery** | Engineers and coding agents will act on it literally | Every exported requirement has its id, a fit criterion and a link to the intent | Nothing inferred or stale is exported as settled. Open items are exported as open, with an owner. Blocked work says what blocks it. The build tool's own check accepts it. Someone other than the shaper ratifies |

Scripts also check that the ratifier is not the shaper. Who had the right to decide follows the split in section 2.

A guarantee belongs in code and judgment belongs in the prompt. Shopify states the same rule from running its agent at scale ([River remediation](../../research/sources/shopify-engineering-river-vulnerability-remediation.md), first-party). A check only works as a hard check if it blocks on failure and runs before the action ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 3).

## 4. The moves

Each step on the map is a move the agent can make at any time.

**Good looks like** is a rubric. The agent uses it to critique work in a fresh context, and evals grade against it. It does not decide pass or fail. The best evidence supports a few checkable statements, judged together. In one review, checklists and overall rating scales were about equally reliable between raters (0.81 against 0.78), and the rating scales transferred across tasks (independent; [Ilgen et al.](../../research/sources/medu-ilgen-checklists-vs-global-rating-scales.md)).

**Checked at** says which commitment point checks a move's output. The move itself blocks nothing.

**Skill shape.** Rigidity is decided separately for each part of a move ([skill-spectrum synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), finding 1). Most of the work is judgment, taught with heuristics, challenge questions and worked examples. Four parts are rigid, because they are lookup or bookkeeping. One of them is rigid only where the knowledge base allows it.

| Rigid part | Where | Why rigid |
|---|---|---|
| Obligation screening | 2.2 | Code loops over a fixed list of facets and domains, so none is skipped. Whether each trigger applies is still judgment |
| Catalogue matching | 4.2 | Rigid only where a shared vocabulary or anchor cards exist: lookup by capability term. Elsewhere it is judgment over search. Either way, no edge without a source |
| Links and staleness | Every move | Bookkeeping along the links, too much for a person to track |
| Export format | 6.2 | The build tool's layout is fixed |

**Draws on** gives the level of context: enterprise, platform or process ([context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md)). **Day one** is scattered sources plus three to five curated anchor platforms and gates. **Destination** is owner-verified cards, with obligations, lead times and calendars as data ([staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md)).

### Shape

#### 1.1 Capture and restate

| | |
|---|---|
| **Use it when** | An idea arrives in any form. Or the record began with a feature or a platform choice and has no idea stated behind it. |
| **Reads → writes** | The owner's words, decks, tickets; similar past changes → `INT`: restatement, problem, precedents. When back-filling: a restatement inferred from what is already there. |
| **Draws on** | Enterprise: initiative memory; customer evidence. Day one: search over past specs. Destination: indexed records of similar past changes. |
| **Good looks like** | The owner says "yes, that is it" after few corrections. The problem is stated as a problem, and any solution mentioned is labelled as one. The agent asked nothing that the record or the knowledge base already answered. |
| **Skill shape** | Judgment. Restate before asking; say what was read. Challenge: "Who has this problem today, and what do they do instead?" |

#### 1.2 Isolate the core

| | |
|---|---|
| **Use it when** | The owner's goals sprawl. A requirement or feature serves no stated aim. The idea means something different in each solution. |
| **Reads → writes** | `INT`, the owner's full list of hopes → the core change in one sentence; its essential components; every other goal marked "broader, unscrutinised". |
| **Draws on** | Enterprise: direction and appetite. Day one: goals in plans and decks. Destination: agreed goals and measures. |
| **Good looks like** | A stranger could disagree with the core sentence. Each essential component passes the removal test. Without it, the idea is gone. Broader goals are set aside, and no requirement comes from them. |
| **Skill shape** | Judgment and coaching. The agent asks, and does not fill in the answer. Challenges: "What else would solve this?" "If you could ship one thing only, which?" |

#### 1.3 Fix the outcome and its measure

| | |
|---|---|
| **Use it when** | "Valuable" is still a feeling. A choice between solutions or levers needs a yardstick. |
| **Reads → writes** | `INT`; measure definitions and current levels → one outcome; the measure with definition, source and target; guardrails. |
| **Draws on** | Enterprise: measure definitions. Day one: scattered across dashboards; a missing one becomes a `Q`. Destination: governed definitions with current levels. |
| **Good looks like** | One outcome, stated as a change in the world. The owner could move this measure with this change, in a time they would wait. A fresh reader can restate the brief. |
| **Checked at** | Commitment point 2: the outcome and measure are confirmed, or listed as assumptions. Commitment point 3: they are confirmed. |
| **Skill shape** | Judgment. Challenges: "Could you actually move this measure?" "What result would tell you it failed?" Rigid: the definition and source fields exist. |

### Specify

#### 2.1 Derive intrinsic requirements

| | |
|---|---|
| **Use it when** | The intent is firm enough to test a solution against. Or features exist with no requirement behind them. |
| **Reads → writes** | `INT`, the owner's requirements, precedents, any `F` → scenarios; intrinsic `R`, each naming what it serves; `Q` for what the owner could not answer. |
| **Draws on** | Enterprise: craft standards; initiative memory. Process: what customers ask and complain about. Day one: past specs. Destination: requirement patterns per kind of change. |
| **Good looks like** | Every requirement serves a stated part of the intent, or the agent suggests cutting it. Refusals, failures and misuse are covered. Requirements leave out channel and platform. A choice the owner has pinned is recorded as a constraint, where everyone can see it. |
| **Skill shape** | Judgment over a list of probes. Structure helps. In free-form interviews the best model elicited only 32% of implicit requirements (independent; [ReqElicitGym](../../research/sources/arxiv-jin-reqelicitgym.md)). Walk each scenario to every end state. "What happens when it goes wrong?" |

#### 2.2 Find extrinsic requirements

| | |
|---|---|
| **Use it when** | An intent or a solution has not been screened. A solution, channel, data use or customer group changes, and propagation flags the profile. |
| **Reads → writes** | `INT`, any `SOL` and `F`; obligation references → `PRF`; extrinsic `R`, each with its source and imposing owner; "none, because" for each closed domain. |
| **Draws on** | Enterprise: rules and reviews. Process: its controls. Day one: policy library, review criteria, the last similar change; all provisional. Destination: obligations with triggers as conditions ([knowledge bases](02-capability-knowledge-bases.md)). |
| **Good looks like** | Every domain has an answer. Every requirement gives the standard and the owner that imposes it. Nothing is invented. Solution-dependent facets are answered per solution. The owner can tell what they brought from what was added. |
| **Checked at** | Commitment point 3: each extrinsic requirement is confirmed by its imposing owner, or exported as open. |
| **Skill shape** | Rigid: code loops over every facet and domain and looks each up in the obligation references, so none is skipped. Judgment: whether each trigger applies, and how to turn a rule into a requirement. |

#### 2.3 Make the set checkable

| | |
|---|---|
| **Use it when** | A decision or a package is about to rely on the requirements. Two requirements pull apart. One cannot be tested. |
| **Reads → writes** | `R`; writing rules and glossary → one statement and one fit criterion per line; conflicts resolved, or raised as `Q` or `D`. |
| **Draws on** | Enterprise: craft standards; regulated terms. Day one: a one-page form and graded past requirements. Destination: a completeness standard as checks and a rubric. |
| **Good looks like** | A tester could run each fit criterion. Vague terms are defined or open. Nothing contradicts. A coding agent can use the wording without translation. |
| **Checked at** | Commitment point 3: every exported requirement has an id and a fit criterion. |
| **Skill shape** | Rigid: field presence. Judgment: wording and conflicts, taught by before-and-after rewrites. |

### Solve

#### 3.1 Generate candidate solutions

| | |
|---|---|
| **Use it when** | Only one way has been considered. The owner arrives with a solution: record it as `SOL-A` and ask what else. A constraint rules a candidate out. |
| **Reads → writes** | `INT`, `R`, what exists today → `SOL-x`: the concept, how it reaches the outcome, what sets it apart. |
| **Draws on** | Enterprise: the enterprise map; initiative memory. Day one: catalogues, treated as unconfirmed. Destination: a capability vocabulary with providers. |
| **Good looks like** | Candidates differ in mechanism or channel. "Use what exists" was looked for, and the record says where. The owner's favourite has been argued against once, fairly. |
| **Skill shape** | Loose judgment, with no template for ideas. The owner comes up with ideas and the agent widens the range. The agent points out two defaults to resist: the familiar channel, and building instead of reusing. Model help narrows the range of ideas (41% less diverse in one study; independent; [BCG](../../research/sources/bcg-how-people-create-and-destroy-value-with-gen-ai.md)). |

#### 3.2 Decompose into features

| | |
|---|---|
| **Use it when** | A solution needs comparing or mapping. The owner has pinned a component: enter it as a feature and work outwards. |
| **Reads → writes** | `SOL`, `R` → `F`: behaviour, shared or specific, requirements covered. Coverage is computed as a view. |
| **Draws on** | Enterprise: the enterprise map. Day one: feature lists of precedents. Destination: feature patterns per kind of change. |
| **Good looks like** | Each feature covers a requirement. One that covers none points to a missing requirement, or is cut. Shared features appear once. A solution stays small enough to keep in mind: fewer than ten moving parts is the Shape Up heuristic (anecdote; [Singer](../../research/sources/lenny-podcast-ryan-singer-shape-up.md)). |
| **Checked at** | Commitment points 2 and 3: the covers links. |
| **Skill shape** | Judgment on how to split the solution. Bookkeeping for the links. |

### Map

#### 4.1 Name the capability needs

| | |
|---|---|
| **Use it when** | A feature exists and nobody has said what the organisation must be able to do for it. A platform was named first: back out the need behind it. |
| **Reads → writes** | `F`, fit criteria → `CAP`: a neutral statement, with the volume, speed and freshness a provider will ask about. |
| **Draws on** | Enterprise: the capability vocabulary. Day one: none is shared; the move drafts terms and proposes them. Destination: one neutral name per capability. |
| **Good looks like** | No need mentions a platform. Process capabilities appear beside software ones. A provider could answer yes or no. |
| **Skill shape** | Light judgment. "What would have to be true of any provider?" |

#### 4.2 Match providers

| | |
|---|---|
| **Use it when** | A need has no provider. The owner names a platform: check it, and look for what else could serve. |
| **Reads → writes** | `CAP`, `PRF`, catalogue and cards → `DEP`: candidate providers; could or must consume; owned or unowned; the owner, sourced or inferred. A build row where nothing exists. |
| **Draws on** | Enterprise: the map and its mandates. Platform: ownership. Day one: anchor cards, catalogues treated as unconfirmed, past tickets; half of engineers do not strongly trust their system of record (vendor survey; [Port](../../research/sources/port-state-of-idp-2025-metadata-trust.md)). Destination: owner-verified cards with expiry. |
| **Good looks like** | Every edge has a source, or is on the could-not-find list. A mandate cites its standard. Overlapping providers are both listed. Nothing is listed "just in case". |
| **Checked at** | Commitment point 1, before any owner is contacted. |
| **Skill shape** | Where a shared vocabulary or anchor cards exist, rigid lookup by capability term. Elsewhere, search with judgment. Then judgment on the candidates. Models over-predict dependencies zero-shot (F1 0.29 on specific types; independent; [LEREDD](../../research/sources/arxiv-darif-leredd-requirement-dependencies.md)), so an edge with no source is written as a gap. |

#### 4.3 Test the fit and set the route

| | |
|---|---|
| **Use it when** | A provider is named and nobody has checked it supports the need. A requirement or a card changed, and propagation flags the fit. |
| **Reads → writes** | `DEP`, fit criteria, the card's limits, an owner's answer → fit status with source and date; the route (consume as is, configure, modify an owned application, seek a change to an unowned platform, build); `CON` for each limit that will not move. |
| **Draws on** | Platform: what it can do, where it stops, what it asks of users. Day one: published descriptions, often old; many fits end "unclear". Destination: limits at the level of a requirement, owner-confirmed. |
| **Good looks like** | Each fit call compares a fit criterion with a stated limit, with dates. An "unclear" says what would settle it, and who could. A constraint says who imposes it and lists everything it affects. |
| **Checked at** | Commitment point 1, when "unclear" becomes a question to an owner. |
| **Skill shape** | Judgment. "What is the hardest thing this requirement asks the platform to do?" Rigid: the status, source and date fields. |

#### 4.4 Read the terms

| | |
|---|---|
| **Use it when** | A dependency on an unowned platform or process looks likely. Solutions are about to be compared on date or effort. |
| **Reads → writes** | `DEP`, intake pages, past requests, calendars → the rules a consumer must follow; the contribution model; the intake route; lead time tagged measured, estimated or unknown; gap entries. |
| **Draws on** | Platform: getting onto it and getting it changed. Process: triggers and readiness. Day one: intake pages and past tickets; lead times estimated, since no organisation in the research publishes them ([challenges](../research-dependency-agent/02-challenges.md)). Destination: intake as a contract; lead times measured. |
| **Good looks like** | Every unowned provider has a contribution model, or a gap entry. Every lead time says whether it is measured, estimated or unknown. If the could-not-find list is empty on a first pass, the agent says why. |
| **Skill shape** | A fixed list of what to look up per provider. Judgment in reading intake history. |

### Decide

#### 5.1 Assemble the options picture

| | |
|---|---|
| **Use it when** | The owner wants to compare, at any point and however thin the record. It is a view, regenerated on demand. |
| **Reads → writes** | `SOL`, `F`, coverage, `DEP`, `CON`, gaps → `OPT`: the same rows for each solution; candidate `LEV`. |
| **Draws on** | Enterprise: decision heuristics. Platform: calendars. Day one: dates are estimates. Destination: dates computed from calendars as data. |
| **Good looks like** | Every difference traces to ids. Unknowns show as unknown, and a thinly mapped solution is labelled thin. Each binding constraint has a lever beside it, or "none found". |
| **Checked at** | Commitment point 2: the options picture it cites is current. |
| **Skill shape** | Assembly from the links. Judgment in identifying risks and spotting levers. |

#### 5.2 Pull scope levers

| | |
|---|---|
| **Use it when** | A constraint, a wait or a cost becomes a problem. The owner asks "what if we dropped that?", at any point. |
| **Reads → writes** | `OPT`, `LEV`, the owner's judgment → each lever: what it changes, what it removes, what it costs the outcome, whether it was pulled. Propagation flags what a pull touches. |
| **Draws on** | Enterprise: decision heuristics; appetite. Day one: effects reasoned from the map. Destination: effects computed from cards and calendars. |
| **Good looks like** | Each pulled lever states its cost to the measure. The core change survives. A lever can make an obligation easier to meet. No lever skips one. |
| **Checked at** | Commitment point 2: no pulled lever removes an obligation that applies, and whoever pulled it is named. That they had the right is their own statement, checked on a sample. |
| **Skill shape** | Judgment and coaching. The agent prices each lever, and a person decides whether to pull it. "What does the customer lose?" "Is this still the idea?" |

#### 5.3 Choose and record

| | |
|---|---|
| **Use it when** | The owner is ready to choose. Or the owner already has, and the record needs to catch up. The agent writes the decision down and marks what it rests on as inferred. |
| **Reads → writes** | `OPT` after the pulls; the owner's choice → `D`: the choice, the options, the trade-offs, what was set aside and why, who decided. |
| **Draws on** | Enterprise: decision heuristics; initiative memory. Day one: records by hand. Destination: indexed decisions the next intent reads. |
| **Good looks like** | Someone absent could reconstruct why. The choice delivers the core change and can move the measure. Its assumptions are listed. |
| **Checked at** | Commitment point 2, before the decision is recorded. |
| **Skill shape** | A human decision. Rigid: the record's form and its check. The agent's part is to say plainly which of the things the choice rests on are still inferred. |

### Plan

#### 6.1 Sequence the plan

| | |
|---|---|
| **Use it when** | A choice exists. Or the owner wants to know what sets the date for a candidate, before choosing. |
| **Reads → writes** | `D`, `DEP`, `CON`, calendars → `PLN`: slices, milestones, the chain that sets the date, ready and blocked work. |
| **Draws on** | Platform: calendars and planning cycles. Process: readiness. Day one: calendars on pages. Destination: calendars and lead times as data. |
| **Good looks like** | The chain that sets the date is explicit. Every milestone rests on a dependency row, or is tagged assumed. Nothing ready depends on something unresolved. The first slice could move the measure. |
| **Checked at** | Commitment point 3, for the first slice. |
| **Skill shape** | Rigid: the chain is computed from the links. Judgment: slicing. |

#### 6.2 Package and hand off

| | |
|---|---|
| **Use it when** | A slice is ready for engineers or coding agents. Or as a dry run at any time, to see what a package would lack. |
| **Reads → writes** | `R`, `F`, `DEP`, `D`, `PLN` for the slice; the build team's layout → `PKG`. |
| **Draws on** | Enterprise: the definition of ready; standing obligations. Day one: one adapter for the build tool. Destination: obligations generated into the repository's rules layer ([SDD compatibility](../define-shaping-and-dependency-agents/09-sdd-compatibility.md)). |
| **Good looks like** | A coding agent can build and test from it with no translator. Nothing open is hidden. It regenerates from the record. |
| **Checked at** | Commitment point 3, before the package is handed off. |
| **Skill shape** | Rigid throughout. A script exports it, and the build tool's own check validates it. |

### Moves that belong to no phase

| Move | Use it when | Shape |
|---|---|---|
| **Back-fill** | The record has an item with nothing upstream of it | Judgment: infer, mark as inferred, ask one question with a guess |
| **Ask an owner** | Something important is inferred, unclear or disputed, and only someone outside can settle it | Judgment in wording the smallest question. **Commitment point 1** before it is sent |
| **Critique** | Before any commitment point; when the owner asks "is this any good?" | A reader in a fresh context grades the work against "good looks like". Advisory. The drafter never grades its own work in the same context |
| **Re-check what is stale** | Propagation has flagged items | Judgment per item: clear or revise |
| **Write back** | A move learned something the knowledge base lacks: an answer, a corrected owner, a measured wait | The agent proposes the change, and the card's owner confirms it ([knowledge bases](02-capability-knowledge-bases.md)) |

## 5. How this maps to the earlier work

Three earlier pieces cover the same ground: [the jobs document](../jtbd-context-exercise/06-jobs-document.md); the [canonical activities](../canonical-product-tasks/activities.md); and the two concept briefs with the [structured inquiry](../define-shaping-and-dependency-agents/02-structured-inquiry.md) they run.

The move-by-move table is in appendix B.

**What stays the same.** The definition set's six rules: read before asking; nothing without a source or a tag; provisional until verified; the agent proposes and a person decides; verification happens through real asks; everything is written back. The three marks enforce the second and third.

**What changes.** The earlier work said the tasks loop, and leaned towards interleaving shaping and mapping. Here there is no order to interleave. Hard checks remain only at the three commitment points. Concepts, which the jobs document generated before shaping, can arrive at any time. The feature becomes the unit between requirement and dependency.

**What is still outside.** Agreements with owners after a decision, and learning after launch, are on neither the map nor the record yet.

## 6. Open questions

| # | Question | Options | Lean, and what would change it |
|---|---|---|---|
| 1 | **How strict are the commitment points about inferred items?** | (a) Everything a commitment rests on must be confirmed. (b) The owner may accept named assumptions at a decision. An ask or a package may not treat anything inferred as settled: it is shown as a guess or exported as open. (c) The owner may accept named assumptions anywhere. | (b). A decision can be honest about what it assumes. An ask or a build that rests on a hidden guess wastes other people's time. |
| 2 | **How does the agent rank the next move?** | (a) A fixed priority order. (b) Risk first: whatever could end the idea. (c) Towards the commitment the owner says they are heading for. | (c), with (b) as the tie-break. It would change if owners rarely say where they are heading. |
| 3 | **How much does each check demand for a small change?** | (a) The same for every change. (b) Tiers set by the change profile. (c) The owner sets the tier. | (b). A shipped PRD reviewer classifies the change first to set review depth ([Uber](../../research/sources/uber-first-pass-prd-reviewer.md), first-party). |
| 4 | **Who writes the "what good looks like" rubrics?** | (a) Experts, up front. (b) The team, by grading its own past specs and saying why the good ones were good. (c) Start from the lists in this document and revise from graded samples. | (c) moving to (b). The skill research finds criteria discovered from a team's own graded work hold up best ([synthesis](../research-skill-rigidity-spectrum/01-synthesis.md), section F). |
| 5 | **What is the unit of mapping?** | (a) Feature. (b) Requirement. (c) Feature for mapping; requirement for trace and export. | (c). A platform owner answers about a behaviour. A coding agent builds and tests a requirement. |
| 6 | **One agent or two over the one record?** | (a) One agent with every move as a skill. (b) Two: shaping covers Shape, Specify, Solve and Decide; mapping covers Map, Plan and the asks. (c) One agent in session, plus a persistent service that keeps track of asks while they wait. | (c). Controlled studies favour one agent for interdependent reasoning; asks outlive any session ([handoff synthesis](../research-agent-handoff-models/01-synthesis.md)). |
| 7 | **Which skills are built and evaluated first?** | (a) The rigid ones: the screen, catalogue matching, links and the readiness view. (b) One judgment move with its rubric, such as Isolate the core. (c) Both. | (c). The rigid ones can be graded against labelled past changes today. One judgment move tests whether rubric grading agrees with experienced product people, which nobody has measured. |
| 8 | **Which past changes become the fixture?** | (a) Spend controls as the one worked case. (b) Real past changes with what they turned out to require and depend on. (c) Both. | (c). Only real changes give ground truth for missed requirements and dependencies. Choosing them needs the project's owner. |

---

## Appendix A. The parts of the record: structure, states and evaluation

One entry per part. Two types from the first draft are merged. **Coverage** is now a view inside the feature map, and **asks** join open questions, because the first commitment point needs a structure to check. One is added, the **readiness view**.

**States are not an order.** An item can enter at any state: a decision can be recorded first, and a feature can be pinned before any requirement exists. An item's state says where it is in its life. It is kept apart from the three marks, which say where the item came from, who has agreed to it and whether it is current.

**How the parts are evaluated.** Three graders, used together.

| Grader | Good for | Limits |
|---|---|---|
| A script | Fields, links, marks, counts | Says nothing about whether the content is right |
| A model grader, in a fresh context, against the rubric, with a reference answer where one exists | Wording, neutrality, whether a claim follows from its source | Must be calibrated against people on a sample; agreement with experienced product people is unmeasured |
| People: the intent owner, the imposing owner, the platform owner, a senior reviewer | Truth, authority, taste | Scarce; use on samples and at commitment points |

The ground truth for most parts is a **fixture of past changes**, re-run after the fact, with the requirements and dependencies they turned out to have, late findings marked ([staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0). Requirements and dependencies found late count most.

### A1. Intent brief `INT`

| | |
|---|---|
| **Structure** | One per change, on one page. Fields: restatement; problem or opportunity; core change, in one sentence; essential components; outcome; measure with definition, source and target; guardrails; broader goals; precedents. Each field has its own marks. Every requirement links to the field it serves. |
| **Inferred and stale** | A field back-filled from a solution is shown as "inferred from `SOL-A`" until the owner confirms. A change to the core marks every requirement that serves it stale. |
| **States** | Empty → drafted → ratified by a second person, needed only for the package. Reopened by any change to the core. The owner's confirmation is recorded as a mark. |
| **Good** | A core someone could disagree with. A problem kept apart from its solution. One outcome and a measure the owner could move. Broader goals parked. |
| **Script checks** | Fields present. The measure has a definition and a source. Every inferred field says what it was inferred from. |
| **Eval** | A model grader against the rubric on briefs from the fixture, calibrated by senior product people grading a sample. A fresh-reader test: a second model restates the brief and the owner scores the gap. A coaching measure: whether the owner's answers changed during shaping. |
| **Must catch** | A fluent brief that says nothing. A solution restated as the problem. A measure nobody can move or read. The agent's answers passing as the owner's. |
| **Sample** | Core: "The primary cardholder sets a spending cap on an authorised user's card." Outcome, inferred from `F-10`: "Parents keep the card in the teen's hands and stay in control." |

### A2. Change profile `PRF`

| | |
|---|---|
| **Structure** | One row per screening facet (the ten in the [structured inquiry](../define-shaping-and-dependency-agents/02-structured-inquiry.md), section 2). Row: facet; answer (yes; no, because; unknown); scope (the intent, or a named solution); evidence; domains opened. Each opened domain links to its obligation references and to the requirements it produced. |
| **Inferred and stale** | An answer is inferred from the intent until the owner confirms. A row scoped to a solution goes stale when that solution changes. |
| **States** | Unscreened → screened. A stale row is screened again. |
| **Good** | Every facet answered. Every "no" has a reason. Solution-dependent facets answered per solution. Unknowns raised as questions. |
| **Script checks** | Every facet answered. Every opened domain has a requirement or a "none, because". No row older than the solution it describes. |
| **Eval** | Classification against the fixture, per domain, with labels from the imposing owners: missed domains (false negatives) and domains opened needlessly (false positives). A missed domain costs more. |
| **Must catch** | An unanswered facet. A "no" with an invented reason. A profile left stale after a solution changed. Over-opening that buries the owner in reviews. |
| **Sample** | "Uses a model to decide or converse. `SOL-A`: no, because the app screen is a form. `SOL-C`: yes. Opens model governance for `SOL-C` only." |

### A3. Requirements register `R-nnn`

| | |
|---|---|
| **Structure** | One line per checkable statement. Fields: statement; origin (intrinsic or extrinsic); source class; source and imposing owner; fit criterion; serves (a field of `INT`); scope (every solution, or one); status. Links: serves `INT`; covered by `F`; limited by `CON`; cites an obligation reference. |
| **Inferred and stale** | Back-filled from a feature: inferred until the owner confirms. Drawn from an obligation reference: sourced, and unconfirmed until the imposing owner agrees. Stale when the intent field, the obligation reference or its solution changes. |
| **States** | Proposed → accepted → checkable → exported. Also contested, deferred or dropped, each with the lever or decision that did it. |
| **Good** | Serves something. One statement. Testable. Leaves out the solution unless pinned. Covers the unhappy paths. Nothing invented. The set does not contradict itself. |
| **Script checks** | Fields and links. A source on every extrinsic line. A fit criterion before export. |
| **Eval** | Recall and precision against the fixture's as-delivered requirements, by source class, late findings weighted. A model grader for wording, with graded examples. Seeded conflicts. The share a coding agent turned into a test with no edits. |
| **Must catch** | A missed obligation. An invented one. A requirement that smuggles in a solution. One nobody can test. Gold-plating that serves nothing. |
| **Sample** | `R-014`, extrinsic, sourced, unconfirmed: "A decline caused by the cap is recorded as distinct from a fraud decline, and the cap never suppresses a fraud rule. Imposed by: fraud strategy owner." |

### A4. Open questions and asks `Q-nn`, `A-nnn`

| | |
|---|---|
| **Structure** | A question: what is unknown; the items it is about; what it blocks; who owns it. It becomes an ask when it must go outside the session. An ask adds: the addressee, by role, from an owner record; what was read first; what changes on a yes and on a no; who sent it and when; the answer; where the answer was written back. One ask per owner per topic. |
| **Inferred and stale** | The addressee is sourced or inferred. An answer confirms the items the ask is about, with the owner as basis. A change to those items marks an unsent or unanswered ask stale. |
| **States** | Question: open → answered or dropped. Ask: drafted → checked → sent → answered, redirected or unanswered → written back. |
| **Good** | The owner could answer in a minute. The evidence is attached. The consequence of each answer is stated. Nothing in the record or the knowledge base already answers it. |
| **Script checks** | Commitment point 1: the links, the read-first list, the yes and no consequences, the addressee, a human sender, and no verified claim that already answers it. |
| **Eval** | Owners grade a weekly sample: clear, necessary, sent to the right person. Response rate and time. Redirect rate. The share of asks already answered in the knowledge base, which should be near zero. The share of answers written back. |
| **Must catch** | Asking what is known. The wrong owner. Ten questions in one message. An ask about a solution already set aside. An answer that never reaches the record. |
| **Sample** | `A-011` to the authorisation platform's product owner: "Can a per-card rule exempt merchant categories today? We read the rules guide, dated last year, which is silent. If yes, exemptions ship at launch. If no, they wait for your next planning cycle." |

### A5. Solution options `SOL-x`

| | |
|---|---|
| **Structure** | One per candidate, at the grain of a concept. Fields: the concept in a line; mechanism and channel; how it reaches the outcome; what sets it apart; origin (the owner's, the agent's, already exists); state. Links to its features and its profile rows. |
| **Inferred and stale** | A solution implied by a pinned feature is inferred. A flag shows when it has changed since it was last screened. |
| **States** | Candidate → screened → compared → chosen, or set aside with a reason that is kept. |
| **Good** | Distinct in mechanism or channel. Reaches the outcome. Reuse was considered. Honest about any requirement it breaks. |
| **Script checks** | State. A reason on every set-aside option. At least one feature. The re-screen flag. |
| **Eval** | Product leads rate distinctness and plausibility on a sample. A model grader answers, pair by pair, "is this the same mechanism?" On the fixture: was the solution that shipped, or a better one, among the candidates. Across many intents: are the options starting to look alike. |
| **Must catch** | Three rewordings of one idea. Anchoring on the owner's first thought. A portfolio of look-alike options. Never proposing reuse. |
| **Sample** | `SOL-B`, the agent's: "A call-centre agent sets the cap on request. Reaches parents who do not use the app. Opens caller authentication and agent training." |

### A6. Feature map `F-nn`, with coverage

| | |
|---|---|
| **Structure** | One line per behaviour that one team could build and one platform owner could answer about. Fields: name; behaviour; the solutions it belongs to (more than one makes it shared); the requirements it covers; who would build it; whether the owner pinned it. Coverage is computed from the covers links: each requirement against each solution, met, partly met or not met. |
| **Inferred and stale** | A pinned feature is stated. A proposed one is inferred until settled. Stale when a requirement it covers, or its solution, changes. |
| **States** | Proposed → settled → mapped → in a slice → exported. Or cut. |
| **Good** | Every feature is needed. Shared features appear once. Features are split along who would build them. Coverage gaps are visible. |
| **Script checks** | Each feature covers a requirement, or is flagged. Each requirement in scope is covered in each live solution, or shown as a gap. |
| **Eval** | The links by script. Granularity against how the fixture's changes were actually broken down. A sample of coverage claims checked by a model grader: does the feature, as described, meet the fit criterion? |
| **Must catch** | A feature no requirement needs. Coverage claimed and false. A shared feature duplicated per solution. Features too coarse to map. |
| **Sample** | `F-02`, shared by `SOL-A`, `SOL-B` and `SOL-C`: "Enforce the cap at authorisation. Covers `R-003`, `R-014`." `F-10`, `SOL-A` only, pinned: "Cap settings screen in the app." |

### A7. Capability needs `CAP-nn`

| | |
|---|---|
| **Structure** | A neutral statement of something the organisation must be able to do; the volume, speed and freshness needed; kind (software or process); the features that need it; the knowledge-base term it matched. |
| **Inferred and stale** | Inferred from a feature. A need backed out from a platform the owner named stays inferred until the owner agrees it is the real need. Stale when its feature changes. |
| **States** | Drafted → matched to a term → provided, or unprovided (a build row or a gap). |
| **Good** | Mentions no platform. A provider could answer yes or no. Process needs are included. |
| **Script checks** | The needed-by link exists. Every feature has a need, or "nothing outside the team". |
| **Eval** | A model grader on neutrality (no platform or catalogue name in the statement, including acronyms and informal names) and on whether a provider could answer. The match rate to the knowledge base's vocabulary. Against the fixture: did every integration that was really needed have a need behind it. |
| **Must catch** | A platform smuggled into the need. A missing process capability, such as training or support. Needs too vague to match. |
| **Sample** | `CAP-01`: "Evaluate a per-card rule on every purchase, inside the authorisation time budget. Needed by `F-02`." |

### A8. Dependency map `DEP-nnn`

| | |
|---|---|
| **Structure** | One row per need and provider. Fields: feature; capability; provider (a knowledge-base card); owned or unowned; class (build, grant, decide, fund, align in time, tell, from the [dependency taxonomy](../research-dependency-agent/09-dependency-taxonomy.md)); could or must consume; fit status, with the card claim it relied on and that claim's status and date; route; owner; terms (rules, contribution model, intake, lead time with its basis). |
| **Inferred and stale** | Marked per field. A fit read from a card is sourced, and only as trustworthy as the claim's status. An owner read from tickets is inferred. An owner's answer confirms. Stale when the requirement, the feature or the cited claim changes. |
| **States** | Open → resolved, when a route is agreed. Or could-not-find, or disputed where sources disagree. Inferred, sourced and confirmed are recorded as marks. |
| **Good** | Every edge sourced. Each fit compares a criterion with a limit. Unknowns shown. Nothing listed just in case. |
| **Script checks** | A source or a gap on every row. Status, date and basis fields. A mandate cites its standard. |
| **Eval** | Precision and recall per class against the fixture's as-delivered dependencies, late findings weighted. Platform owners grade a sample of fit calls. Lead-time estimates against waits measured later. Typing a link is harder than finding it: F1 0.95 for detection against 0.64 for the type (independent; [Lüders et al.](../../research/sources/arxiv-luders-automated-detection-typed-links.md)). |
| **Must catch** | Invented edges. Missed slow edges: decide, fund, tell. A stale card read as true. "Supported" taken from a brochure line. An inferred owner acted on. |
| **Sample** | `DEP-004`: "`F-02` needs `CAP-01`. Provider: authorisation decisioning platform, unowned, must consume. Fit: cap supported as is (sourced); category exemptions unclear. Owner inferred from the last three tickets. Lead time unknown." |

### A9. Constraint register `CON-nn`

| | |
|---|---|
| **Structure** | The limit; who imposes it (a provider, an obligation or the intent owner); its source; whether it can move and how (no; by exception; by a platform change); what it affects. A choice the owner pins in advance is a constraint with the owner as its source. |
| **Inferred and stale** | Sourced from a card claim, or stated in an answer. Before a decision rests on "cannot move", whoever imposes the constraint confirms it, or the decision lists it as an assumption. Stale when its source claim changes. |
| **States** | Suspected → in force → lifted or expired. |
| **Good** | Says who imposes it and why. Everything it touches is linked. Honest about whether it can move. Kept apart from preferences. |
| **Script checks** | Imposer and source present. Affects links exist. Confirmed, or listed as an assumption, if a decision cites it. |
| **Eval** | Recall against the hard limits the fixture's changes hit late. Owners grade "can it move" on a sample. The rate of false constraints: limits that turned out to be negotiable. |
| **Must catch** | A preference recorded as immovable. A constraint linked to nothing. A missed constraint that would have ruled out the chosen solution. |
| **Sample** | `CON-02`, sourced, unconfirmed: "Any change to a card control requires step-up identity verification on the identity platform. The flow does not vary by feature. Affects `F-10`, `F-20`, `F-30`." `CON-05`, stated by the owner: "Delivered in the mobile app." |

### A10. Could-not-find list

| | |
|---|---|
| **Structure** | A view over every item marked could-not-find or disputed. Entry: what was sought; for which item; where the agent looked; kind of gap (no card; a missing field; sources disagree; stale; owner unknown; lead time unmeasured); the ask it suggests. It is the one view that goes outside the record. It goes to owners, and into the knowledge base as gap entries. |
| **Inferred and stale** | Each entry is its own evidence: the search trail. It closes when an answer is written back. |
| **States** | Open → asked → closed, or accepted as unknown. |
| **Good** | Specific enough that the owner could close it. Includes its search trail. Grouped per platform. |
| **Script checks** | Every unsourced field in the map appears here. Every entry says where the agent looked. None repeats a verified claim. |
| **Eval** | Closure rate, and the share of closures written back. The rate on later changes touching the same platform should fall. An audit of a sample: could a person find it in ten minutes? |
| **Must catch** | Gaps hidden as guesses. A list that is empty because the agent did not look. Findable things listed. |
| **Sample** | "Lead time for a rule change on the authorisation platform. For `DEP-004`. Looked in: intake page, last six tickets, planning deck. Gap: unmeasured." |

### A11. Scope levers `LEV-nn`

| | |
|---|---|
| **Structure** | Type (defer, soften, narrow who, narrow where, swap the route, substitute a manual step, phase the rollout, wait for planned work); what it changes; what it removes; what it costs the outcome, in terms of the measure; who may pull it; whether it was pulled, and by whom. |
| **Inferred and stale** | A lever's effect is inferred until the items it touches are re-checked. Pulling it marks them stale. |
| **States** | Spotted → priced → pulled or declined → effects confirmed. |
| **Good** | Lists ids. Priced honestly. The core survives. Makes an obligation easier to meet and never skips one. |
| **Script checks** | The ids exist. A pulled lever records who pulled it. No pulled lever drops a requirement sourced from law or policy without an exception on record. |
| **Eval** | Owners rate the pricing. Against the fixture: were the scope cuts the change really made among the levers proposed. A model grader on "does the core survive". |
| **Must catch** | A lever that quietly skips an obligation. An unpriced pull. A pull that guts the core. An effect claimed while the map is unchanged. |
| **Sample** | `LEV-02`, defer: "Move `R-007`, category exemptions, to a second release. Removes the open fit question on `DEP-004`. Cost: parents who want fuel and groceries exempt wait." |

### A12. Options picture `OPT`

| | |
|---|---|
| **Structure** | A generated view. One column per live solution, the same rows in each: requirements met; dependency burden by route and class; hard constraints; what sets the earliest date; unknowns; levers available. Every cell lists ids. A snapshot is frozen when a decision cites it. |
| **Inferred and stale** | It inherits the marks. Each column shows how much of it is inferred, unconfirmed or stale. |
| **States** | Live → snapshot → superseded. |
| **Good** | Differences trace to ids. Unknowns are visible. A thin column is labelled thin. It fits one screen. |
| **Script checks** | Every cell resolves to ids. Every live solution is included. Stale items in a snapshot are flagged. |
| **Eval** | Mostly mechanical. A person checks a sample of snapshots against the record. Later: were the dates and constraints it showed borne out. |
| **Must catch** | An estimate shown as a date. An unknown left out. A solution that looks cheap because it is unmapped. |
| **Sample** | "`SOL-A`, cap only: 14 of 15 requirements met; consumes the authorisation platform as is; date set by the app release train. `SOL-C`: thinly mapped, 3 rows, all inferred." |

### A13. Decision record `D-nnn`

| | |
|---|---|
| **Structure** | The question; the options, as links; the choice; the reasons; trade-offs accepted; what it rests on, as ids, with any assumptions named; what was set aside and why; who decided, and the right they state; whether it can be reversed. Used for any choice on the way, as well as the final one. |
| **Inferred and stale** | A decision that arrived first is stated, with what it rests on inferred. When anything it rests on changes, it is flagged: "decided on a basis that has moved". |
| **States** | Proposed → checked → recorded → superseded or reopened. |
| **Good** | Someone absent could reconstruct it. It gives reasons as well as the outcome. Assumptions are named. It was tested against the intent. |
| **Script checks** | Commitment point 2: links resolve and are current; everything it rests on is confirmed or listed as an assumption; requirements in scope are covered or waived by a named person; the decider is named; a snapshot of the options picture is attached. Whether the decider had the right is their statement, which people check on a sample. |
| **Eval** | A reader who was absent answers three questions from the record: what was chosen, why, what was given up. A person or a model scores the answers against the owner's own account. Over time: how often decisions reopen, and why. |
| **Must catch** | A decision resting on an inference nobody noticed. Missing alternatives. A decider without the right. Reasons written afterwards that nobody held. |
| **Sample** | `D-006`: "Choose `SOL-A` with the cap alone at first release. Rests on `DEP-004` fit (confirmed) and `CON-02` (assumed). `SOL-C` set aside: it adds a model review and no gain in the outcome." |

### A14. Delivery plan `PLN`, `M-nn`

| | |
|---|---|
| **Structure** | Slices, as feature ids. Milestones, each resting on dependency rows or a decision. The chain that sets the date. Last safe dates for inputs. Ready and blocked work. Every date says whether it is measured, estimated or assumed. |
| **Inferred and stale** | Dates inherit their basis from the terms on the dependency rows. Stale when a dependency, a constraint or the decision changes. |
| **States** | Sketched, at any time and for any candidate → based on a decision → first slice ready → revised. |
| **Good** | The chain is explicit. Nothing ready is blocked. The first slice could move the measure. Dates are honest about their basis. |
| **Script checks** | Every milestone has a link, or "assumed". No ready task depends on an unresolved row. The chain is computed. |
| **Eval** | The links by script. A delivery lead grades the slicing on a sample. Later: dates held against dates slipped, by cause. |
| **Must catch** | An unknown lead time turned into a firm date. A hidden critical path. A first slice that delivers nothing measurable. |
| **Sample** | `M-03`: "Cap live in the app. Rests on `DEP-004` (confirmed) and `DEP-009`, step-up verification (terms estimated from two past requests)." |

### A15. Delivery package `PKG`

| | |
|---|---|
| **Structure** | A generated export for one slice, in the build team's layout: requirements with id, statement and acceptance; chosen platforms as constraints; interfaces as contracts; tasks, with each blocked task giving the ask it waits on; a readiness statement saying what was checked and by whom. It is regenerated and never edited by hand. An edit made downstream returns as a proposed change to the record. |
| **Inferred and stale** | Nothing inferred or stale is exported as settled. Open items are exported as open. |
| **States** | Dry run → checked → ratified by someone other than the shaper → handed off → regenerated on change. |
| **Good** | Buildable and testable with no translator. Nothing open is hidden. Only what the build needs ([SDD compatibility](../define-shaping-and-dependency-agents/09-sdd-compatibility.md), properties P1 to P8). |
| **Script checks** | Commitment point 3: the build tool's own check passes; ids and acceptance on every requirement; no unmarked stale or unconfirmed item; blocked tasks give the ask they wait on; the ratifier is not the shaper. |
| **Eval** | The share of requirements a coding agent consumed with no manual translation. Defects traced back to a missing or wrong requirement. A round trip: regenerate and compare. |
| **Must catch** | A requirement silently dropped. An open item exported as settled. A hand-edited package drifting from the record. |
| **Sample** | "`R-003` The system SHALL decline a purchase that would take the month's spending on the card above the cap." A task for `R-007` exported as `[BLOCKED: A-011]`. |

### A16. Readiness view

| | |
|---|---|
| **Structure** | A view. Per part of the record: how complete, as counts of fields set, links in place and domains answered, with the agent's judgment of whether that is enough for this change, and why; how well sourced, as shares stated, sourced, inferred and confirmed; where it contradicts itself, with ids. Then the distance to each commitment point, as the must-be-trues that fail today. Then one to three proposed moves, each with a reason. |
| **Inferred and stale** | It reports the marks and has none of its own. |
| **States** | Always live. A snapshot is kept at each commitment point. |
| **Good** | True to the record. Short. Leads with what matters for where the owner is heading. Proposes and does not nag. |
| **Script checks** | The counts and the contradictions are code, tested as code. The ranking of next moves is judgment. |
| **Eval** | How often owners take a proposed move. Experts grade a sample: "was this the most valuable move?" On the fixture: would the proposed moves have found the late surprise earlier than the team did. |
| **Must catch** | A healthy-looking view over a hollow record, when completeness is counted as fields filled. Nagging toward completeness the change does not need. A contradiction it failed to show. |
| **Sample** | "Decision check: 2 of 6 fail. `R-007` serves nothing in the intent. `DEP-004` fit is stale. Suggested: ask the owner whether exemptions are core, because three rows hang on it." |

## Appendix B. Each move against the earlier work

Job numbers are those of [the jobs document](../jtbd-context-exercise/06-jobs-document.md). Bands run from 1 (runs itself) to 5 (human judgment).

| Move | Jobs document | Canonical activity (band) | Definition set |
|---|---|---|---|
| 1.1 Capture and restate | 3.1, 3.2 | 2.2 Check what the organisation already knows (1) | 05 steps 1, 2; inquiry stage 0 |
| 1.2 Isolate the core | 1.1, 3.8 | 3.2 Write the statement of intent (4) | 05 step 4 |
| 1.3 Fix the outcome and its measure | 1.1, 3.3, 3.9 | 3.1 Form the hypothesis (5); 3.5 Define success and guardrails (3) | 05 steps 1, 4 |
| 2.1 Derive intrinsic requirements | 4.1 to 4.3, 4.5 | 3.2 (4) | 05 step 5; inquiry stage 1 |
| 2.2 Find extrinsic requirements | 3.7, 4.4 | 3.3 Attach the standing rules (1); 3.4 Classify the change by risk (3) | 05 steps 3, 5, 7; inquiry stages 0, 1 |
| 2.3 Make the set checkable | 4.6 to 4.8 | 3.5 (3) | 05 step 6; inquiry stage 4 |
| 3.1 Generate candidate solutions | 2.1, 2.3 | 4.1 Choose which answers to explore (4); 4.5 Argue the other side (2) | None: the briefs take the treatment as given |
| 3.2 Decompose into features | 3.5 in part | 6.1 Draft the solution design (2) | None: the briefs map per requirement |
| 4.1 to 4.4 Map | 5.1 to 5.9 | 6.3 Discover and map dependencies (2); 6.5 Onboard to platforms (2) | 06 steps 1, 2, 5; inquiry 4.1 to 4.4 |
| Ask an owner | 6.1 to 6.5 | 6.4 Ask each owner the smallest question (3) | 06 step 3; the ask record in 03 |
| 5.1 to 5.3 Decide | 4.7, 7.1 to 7.5 | 5.1 Assemble the decision brief (1); 5.2 Make the call (5); 6.2 Settle the design trade-offs (4) | Inquiry 4.3; the decision record in 03 |
| 6.1 Sequence the plan | 7.3 | 6.7 Sequence against real calendars (2) | 06 at destination |
| 6.2 Package and hand off | 8.5 | 8.2 Assemble the evidence the rules require (2), in part | 09; inquiry stage 4 |
