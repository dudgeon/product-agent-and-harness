# The capability knowledge bases: how they are structured and how to tell they are fit for the work

Date: 2026-12-14. Draft for review. Companion to [01-work-steps.md](01-work-steps.md), which sets out the map of the work, the record each change fills and the moves an agent makes on it. Written for the same setting: a large, matrixed, platform-centric, regulated organisation, never named. The running example is the same fictional one: a card issuer lets a parent cap a child's card spending.

An agent can map a change only as well as the organisation is written down. The moves need to know what platforms exist, what each can do, where each stops, what each asks of its users, how to get one changed, which reviews decide and which obligations apply. Today that knowledge is spread across catalogues, wikis, tickets and people's heads. Gathered into small cards, each with an owner and a date, it becomes something every change both uses and improves. That is the opportunity.

This document answers two questions. How should that knowledge be structured so the moves can use it? And how would anyone know it is complete, correct and suitable for the work?

It builds on the [context-layer model](../define-shaping-and-dependency-agents/03-context-layer-model.md), the [trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), the [dependency taxonomy](../research-dependency-agent/09-dependency-taxonomy.md), the [context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md) and the [staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md). Where they already settle something, this document links to them instead of repeating it.

## 1. What the moves ask of it

Each move asks the knowledge base a small set of questions. Those questions decide what a card needs to contain. Later they become the test of whether the knowledge base is suitable.

| Move | What it asks | Where the answer is kept |
|---|---|---|
| 1.1 Capture and restate | Has something like this been done before? What happened? | Past records |
| 2.1 Derive intrinsic requirements | What did similar changes turn out to need? | Past records |
| 2.2 Find extrinsic requirements | Which obligations apply to a change like this? When does each apply? What does it require? Who rules on the edge cases? | Obligation references; gate cards |
| 3.1 Generate candidate solutions | What already does this? What did similar changes use? | Capability entries; platform cards; past records |
| 4.1 Name the capability needs | What is this capability called here? | Capability entries |
| 4.2 Match providers | Who provides it? Is one mandated? Who owns it? | Capability entries; platform and process cards; obligation references |
| 4.3 Test the fit and set the route | Can it do this, at this volume and speed? Where does it stop? What will not bend? | Platform and process cards: what it can do and where it stops |
| 4.4 Read the terms | What must a consumer do? How do you get on, or get it changed? Who may make the change? How long does it take? | Platform and process cards: what it asks, getting on and getting changed; gate cards; lead-time observations |
| Ask an owner | Who answers for this, and through which channel? Has this been asked before? | Owner records; past asks and their answers |
| 5.1, 5.2 Decide | What sets the date? Which limits can move? What was decided last time, and why? | Calendars; lead-time observations; rulings and decision records |
| 6.1 Sequence the plan | When are the release trains, freezes and planning windows? | Calendars on platform and process cards |
| Back-fill, when the owner starts from a platform | What does this platform provide? Which obligations and reviews come with using it? | Platform and process cards; the capability entries, obligations and gate cards they link to |

Most of these questions run forwards, from a need to a provider. Back-fill runs the other way. When the owner starts from a platform, the agent reads from the platform card to the capabilities it provides, and to the obligations and reviews that come with it. So the links in section 3 have to work in both directions. Past records are the records of earlier changes ([01, section 2](01-work-steps.md)). They are not cards, but the moves read them alongside the cards.

## 2. The unit of knowledge

### 2.1 Five kinds of card, three supporting records

| Kind | One per | Contains | Kept by |
|---|---|---|---|
| **Capability entry** | Thing the organisation can do, in neutral terms | Name; synonyms; a one-line definition; the providers; any mandate to use one of them | Whoever keeps the shared vocabulary |
| **Platform card** | Platform or shared capability provider | Five sections: identity and ownership; what it can do and where it stops; what it asks of its users; getting onto it and getting it changed; experience and judgment | The platform's owner |
| **Process card** | Operational process a change must fit into: servicing, disputes, complaints, training | The same five sections, read for a process: identity; what triggers it; what readiness takes; the rules and controls that apply to it; experience | The process's owner |
| **Gate card** | Review or approval that decides | Whether a person must judge or policy can decide on evidence; when it applies; what it checks; the evidence it wants; the route in; who may not decide | The function that owns the gate |
| **Obligation reference** | Obligation: a law, a policy, a standard, a business rule, a contract term | A link to the authoritative text; when it applies; what it requires, as reusable requirement statements; who interprets it; the gate that checks it; prior rulings | The policy's owner |
| *Owner record* | Subject and role | Role; team; channel; how ownership was established; when it was last confirmed; who succeeds | Kept with the card it belongs to |
| *Lead-time observation* | Measured wait | Subject; stage; elapsed working days; measured or estimated. By platform and gate, never by person | Kept with the card it belongs to |
| *Ruling or decision record* | Reusable answer or choice | The question; the answer; the reasons; who gave it; whether it generalises | Kept with the card it belongs to |

The context-layer model defines seven of these, with the fields for each ([03, section 2](../define-shaping-and-dependency-agents/03-context-layer-model.md)). This document adds two options beyond it. Both are leans, pending open question 1 in section 10.

| Option | For | Against | Lean |
|---|---|---|---|
| A separate **capability entry**, as a thin index over the cards | Matching starts from a neutral need (move 4.1). Without a shared term, the same capability is found under three names or not at all | One more thing to keep; a vocabulary nobody owns goes stale | Add it, keep it thin, and grow it only from needs that real changes recorded |
| A **process card** apart from the gate card | A gate is resolved by a decision. A process is resolved by being ready for it: scripts, training, staffing. The context taxonomy treats processes as their own level | Some reviews are both | Split, as the context taxonomy already does |

### 2.2 Inside a card: claims

A card is a set of **claims**. A claim is one statement, small enough to be clearly true or false. It is written at the same level of detail as a requirement, so the two can be compared ([context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md), D2). Limits, times and calendars go in fixed fields, whose exact format is still to be defined. Reasons, lessons and rules of thumb stay free text.

The platform card for the fictional authorisation decisioning platform, one claim per section:

| Section | A claim | Form |
|---|---|---|
| Identity and ownership | "Decides every card authorisation. Owned by the authorisation platform team; answers through its product owner." | Fixed |
| What it can do and where it stops | "Evaluates per-card rules at authorisation. Rule inputs: amount, merchant category, channel. A per-card rule cannot include category exemptions today." | Fixed, at requirement level |
| What it asks of its users | "Any new rule type needs a fraud strategy review before release." | Fixed, linked to the obligation |
| Getting onto it and getting it changed | "The platform team builds all rule changes. No contributions. Requests enter at quarterly planning." | Fixed. The contribution model is one of a short list of types, still to be defined |
| Experience and judgment | "Teams that asked late in a quarter waited a full cycle." | Free text, with its source |

Four rules keep claims useful.

1. **A negative is a claim.** "No self-service configuration" is knowledge. Write it down.
2. **"Not known" is an entry.** An empty section and a section marked "not known" mean different things. Only the second tells the next reader there is no point looking again.
3. **A card links to the technical documentation and never copies it.** The same goes for policy text. The obligation reference links to the authoritative text and never replaces it.
4. **A changed claim is a new claim.** A correction, or any other change to what a claim says, is written as a new claim that supersedes the old one. The old claim stays, marked superseded, so a closed decision can still show what it relied on. Open records that cite the old claim go stale (section 3). A rewording that keeps the meaning can be an edit in place; the owner says which it is.

## 3. How the cards link

**Card to card.**

| From | To | Why |
|---|---|---|
| Capability entry | Its provider cards | Matching: need → term → providers |
| Platform or process card | An owner record | Who to ask |
| Platform card | The obligations it imposes on consumers; the gates on its intake | Consuming it brings requirements and reviews with it |
| Process card | The platforms it runs on | A change to the platform changes the process |
| Gate card | The obligations it checks | Screening leads to the right review |
| Obligation reference | Its interpreter; its gate; prior rulings | Edge cases go to the right person, once |
| Lead-time observation | Its subject card | Waits roll up by platform and gate |
| Any claim | A conflicting claim | Disagreement is shown, with both sources |

**Record to knowledge base.** The record of a change ([01, section 2](01-work-steps.md)) points into the knowledge base at five places.

| Record item | Points at | What the link is for |
|---|---|---|
| Change profile row | An obligation's "applies when" | Why a domain was opened or closed |
| Extrinsic requirement `R` | An obligation reference | The source and the imposing owner |
| Capability need `CAP` | A capability entry | The match |
| Dependency row `DEP`, constraint `CON` | A card **and the claim relied on**, with the claim's status and date | The fit call, and what goes stale if the claim changes |
| Ask `A` | An owner record; then, with the answer, the claim it wrote or corrected | Who was asked; where the answer now lives |

Linking to the claim as well as the card lets change propagation work across changes. When a claim is superseded, every open record that cites it goes stale, and that record's owner is told why.

Links are plain references: a slug or a stable id. That keeps the knowledge base portable, whatever store it is kept in ([03, section 2.9](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

## 4. Provenance, ownership, freshness and verification

### 4.1 The provenance block on each claim

This is the context-layer model's provenance block, unchanged ([03, section 2.1](../define-shaping-and-dependency-agents/03-context-layer-model.md)). This section assumes the block is kept per claim. Whether every claim needs one, or only the claims that drive action, is open question 2 in section 10. Either way, the claims that dependency rows and constraints cite need their own block, or the links in section 3 cannot go stale correctly.

| Field | Contains |
|---|---|
| Source and source kind | What the claim rests on: an owner's statement, a document, a system of record, ticket history, chat, an inference, an observation |
| Recorded by, on | The agent or person, and the date |
| Status | Provisional · verified · disputed · expired · superseded |
| Verified by, on | A named role, and the date |
| Expires on | After this date it shows as unverified |
| Confidence | The agent's own estimate, kept apart from status |

Status says what a person has done. Confidence says what the agent thinks. An inferred owner at high confidence is still provisional.

### 4.2 Who may verify

Verification counts when it comes from whoever has the right to state the claim: the platform's owner for its limits, the policy's owner for an obligation. Confirmation from anyone else counts only as a source ([trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), C2). Ownership is recorded by role, with a channel, never as a personal address.

### 4.3 What a move may do with a claim

| Use | Example | Status it needs |
|---|---|---|
| **Read** | Draft a map; propose a candidate; draft an ask | Any, shown with its label |
| **Act** | Send an ask to the owner on the card; let a decision rest on a fit call | Verified for the fields that drive the act: owner, route, limit. Otherwise the record lists it as an assumption |
| **Rule** | A policy closes a routine gate from the claim | Destination only: generated from a system of record, or verified and near-complete |

This is how the knowledge base connects to the three commitment points in the work-steps document. An ask can be drafted to a provisional owner. It is sent to a verified owner, or sent flagged as a guess about who owns the subject. A decision may rest on an unverified fit call only if the decision lists it as an assumption.

### 4.4 How claims become trusted: the options

The trust criteria document scores thirteen mechanisms and offers four packages ([04, section 4](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)).

| Package | In short | Strong on | Weak on |
|---|---|---|---|
| Labelled and expiring | Everything enters with a label; age demotes it | Coverage; owner cost | Nothing is ever certainly right |
| Owner-gated core, labelled periphery | Owners verify what drives action; the rest is labelled | Accuracy where it matters | Owners' response rate is the ceiling |
| Derived where possible, curated where not | Generate from systems of record; curate the rest | Freshness | Integration cost; the entries that cause delay are the least derivable |
| Community-maintained | Readers correct and vote | Owner cost | Authority; obsolescence goes unseen |

**Lean: owner-gated core, labelled periphery.** The evidence below supports it.

- Stripe trusted its internal documentation only once owners verified it; unverified pages drift out and are archived ([Stripe panel](../../research/sources/stripe-sessions-2024-10x-engineer-panel.md), first-party; [teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)).
- A write-back memory that checks each citation before use lifted a merge rate from 83% to 90% in an A/B test ([GitHub](../../research/sources/github-blog-agentic-memory-copilot.md), first-party).
- Readers notice what is obsolete and rarely fix it: 20.5% of flagged answers were updated ([Zhang et al.](../../research/sources/arxiv-zhang-obsolete-answers-stack-overflow.md), independent).
- Half of engineers do not strongly trust their system of record ([Port](../../research/sources/port-state-of-idp-2025-metadata-trust.md), vendor survey).

The cheapest way to re-verify a claim is for its owner to review it and update its date, when a change next needs it ([04, section 6.6](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). Nobody has measured how long each kind of claim stays true. The trust criteria expect owner records to go out of date fastest, because one is wrong the day its person moves teams; that has not been measured either ([04, section 1](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)).

### 4.5 Who writes

| Option | Evidence | Lean |
|---|---|---|
| Owners write their cards | The agent-ready checklist lets an owner act without waiting ([first move](../research-dependency-agent/06-mvp.md), section 4) | Welcome, never required |
| The agent drafts from sources as a by-product of real work; the owner confirms | No company in the library runs a dedicated context-creation agent. Capture is built into the agents people already use, with a human owner at the point of capture ([teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)) | **The default** |
| A standalone curation agent mines everything | It floods owners with requests that no real change needs ([maturity model](../research-dependency-agent/05-maturity-model.md), section 5) | Avoid |

## 5. Gaps are entries

What the knowledge base lacks is recorded with the same care as what it contains. Each item on a change's could-not-find list is added to the card it concerns as a gap entry.

| Kind of gap | Example | What closes it |
|---|---|---|
| No card | A platform three changes depend on, undescribed | A card, drafted from sources, offered to the owner |
| Missing claim | No statement of whether rules can include exemptions | The smallest question, added to a real ask |
| Conflict | The guide says overnight; a recent answer says same day | The owner decides; the wrong claim is superseded; a correction is offered at the source |
| Stale | Past its expiry | A date-change review |
| Owner unknown | The catalogue names a team that was reorganised | Whoever answered the last tickets, confirmed |
| Unmeasured | No lead time for a rule change | The agent's own timing of the next request |

A gap entry says what was sought, where the agent looked, and how many changes have sought it. Counted across changes, gaps become a **demand ledger**: which platforms many changes depend on but nobody has described, which question owners answer again and again, where the time goes. The ledger reports platforms and gates and never people ([03, section 4.2](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

The loop that closes a gap is always the same. A gap, an ask, an answer, a provisional claim with the owner as its source, the owner's confirmation, a verified claim. The next change reads the claim and does not ask.

## 6. How the moves query it

**The contract.** Every answer returns the claim, its source, its status and its date. Or it returns "not found", with where it looked. Never a blank, and never a paraphrase with no claim behind it.

| Query shape | Used by | How | Character |
|---|---|---|---|
| **Screen** | 2.2 | Code loops over every obligation, so none is skipped. For each, the agent judges whether its "applies when" fits the change profile, and says why. No search | Rigid loop; judgment on each trigger |
| **Look up by term** | 3.1, 4.1, 4.2 | Where a shared vocabulary or anchor cards exist, capability term and synonyms → providers. Elsewhere, search over raw sources | Rigid where the vocabulary exists; judgment elsewhere |
| **Look up by provider** | Back-fill | Platform or process card → the capabilities it provides → the obligations and gates it links to | Rigid where the links exist |
| **Compare** | 4.3, 5.1 | Pull the card's limits; set them beside a requirement's fit criterion | Judgment over retrieved claims |
| **Read the terms** | 4.4, 6.1 | A fixed list of fields per provider: rules, contribution model, intake, lead time, calendar | Rigid |
| **Find precedent** | 1.1, 2.1, 2.2, 4.x | Past records of the same kind of change: what they required and depended on | Judgment |

**Where an answer comes from, in order.**

| Source | Day one | Destination |
|---|---|---|
| The cards | Three to five anchors, owner-verified; thin elsewhere | Every common-path platform, gate and obligation |
| Raw sources: enterprise search, tickets and intake history, catalogues, chat and the directory | The main source. Each finding enters as a provisional claim, so the search is not repeated | A fallback |
| The owner's agent | Absent | Answers within what the owner has said it may answer |

**How much a card needs to contain depends on which moves use it.** The context taxonomy's four levels of readiness set this out.

| Level | What exists | Moves it supports |
|---|---|---|
| Listed | Identity and ownership | 3.1, 4.2: finding candidates |
| Described | Adds what it can do, where it stops, what it asks | 4.3, 4.4: checking fit and terms against the written record |
| Conversational (a later stage) | Adds getting it changed, experience, the owner's own questions; passes known-answer tests | Asks answered by the owner's agent |
| Trusted to commit (a later stage) | Passes replay tests; the owner has set what its agent may agree alone | Commitments made agent to agent |

A card's level and its claims' status work together. The level says which sections exist. Each claim's status says how far a move may rely on it (section 4.3). A Described card with provisional limits is enough to draft a fit call. Acting on that call needs those claims verified, or the decision lists them as assumptions. The last two levels are later stages: no move in the work-steps document relies on an owner's agent yet, and agreements made agent to agent are outside its map.

## 7. Evaluating it

Four questions, each with its own test.

| Question | Test | Unit |
|---|---|---|
| **Complete?** Does it contain what real changes needed? | Replay of past changes | Recall of obligations and dependencies |
| **Suitable?** Can each move answer its questions from it? | Known-answer question sets, per move | Share answered correctly, with a source |
| **Correct and fresh?** Is what it says true now? | Owner-graded samples; re-verification; seeded errors | Accuracy by status; staleness; half-life |
| **Growing?** Does use improve it? | Counts from the records and asks | Verification rate; reuse rate; gaps closed |

### 7.1 Completeness: replay real changes

Take changes that have shipped. For each, list what it turned out to require and depend on, with late findings marked. Then ask of every item: did the knowledge base, as it is now, contain the card and the claim that would have brought it up at the start?

| Measure | How | Read it as |
|---|---|---|
| Recall at card level | Share of the fixture's platforms, processes, gates and obligations that have a card | Is the subject known at all |
| Recall at claim level | Share of the fixture's obligations and dependencies for which a claim would have brought up the item | Is the right thing written down |
| By obligation domain and by dependency class | The same, split: build, grant, decide, fund, align in time, tell | Where the knowledge base has nothing. Expect decide, fund and tell to be weakest ([07](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0) |
| Late-finding recall | Recall on the items the original team found late | The number that matters most. Would it have prevented a surprise? |
| Facet coverage | Share of a card's required sections with content, or an explicit "none" or "not known" | Is each card whole |
| Could-not-find rate | Gaps per change, over time | Is it filling up |

Measure two kinds of recall separately. **Knowledge-base recall** asks whether the knowledge is there, given perfect retrieval. **Move recall** asks whether the move found it. The gap between them shows whether to fix the cards or the skill.

Recall on its own rewards listing everything. Pair it with the share of cards and claims that no change has read.

### 7.2 Suitability: question sets per move

For each move, write its questions (section 1) for each anchor card, and agree the answers with the card's owner. Run the set against the knowledge base on a schedule.

| Move | A question for the fictional authorisation platform | Agreed answer |
|---|---|---|
| 4.2 | Must a card-level spending rule be enforced here, or could the app enforce it? | Here. Mandated by the authorisation standard |
| 4.3 | Can a per-card rule exempt merchant categories? | No, not today |
| 4.4 | Who may build a new rule type, and how is it requested? | The platform team only; at quarterly planning |
| 4.4 | How long from request to a rule in production? | Not known. Unmeasured |
| Ask | Who answers a question about rule inputs? | The platform's product owner, through its intake channel |

Score three things. **Right, with a source.** **Right to abstain:** "not known" where the agreed answer is "not known". A confident wrong answer scores below an honest abstention. **Right grain:** the answer is specific enough to set beside a fit criterion.

Then test end to end. Run the Map moves on the fixture twice, once with the cards and once from raw sources alone. Compare the precision and recall of the dependency rows, and the asks avoided. That difference measures what the knowledge base adds.

### 7.3 Correctness and freshness

The trust criteria document designs these studies in full ([04, section 5](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). The ones a pilot needs:

| Measure | How |
|---|---|
| Accuracy, by status and source kind | Each month the subject's owner grades a sample of claims per kind. That document proposes 30 to 50 per kind. The gap between provisional and verified claims is what matters |
| Authority | Share of verified claims whose verifier has the right to state them |
| Staleness | Share of claims past expiry |
| Half-life | Freeze a cohort of verified claims; re-verify at 30, 60, 90 and 180 days; count what changed. Sets the expiry per kind |
| Source support | Re-read each claim's source; does it still say so? |
| Seeded errors | Plant known-wrong claims; time their detection, and note who caught them |
| Conflicts | Open conflicts per subject; time to a ruling |

### 7.4 Growth through use

Everyday use is the best test of the knowledge base, because every ask checks something. An owner's answer that contradicts a verified claim is an error found.

| Measure | What it shows |
|---|---|
| Verification rate | Share of proposed claims and cards a named owner confirmed |
| Reuse rate | Share of a new change's dependency rows that came from an earlier change's verified claims |
| Wait time, per platform and gate | A measurement nobody has today |
| Questions avoided | Asks not sent because the card answered |
| Gaps closed, and written back | Whether answers reach the cards |
| Corrections accepted at the source | Whether the catalogue and the runbook get fixed too |
| Considerations raised in session | What a decision turned on that no card held |

The first three are the numbers the first-move research reports from week one ([06 MVP](../research-dependency-agent/06-mvp.md), section 5). None of the sources in the library measures whether context compounds over time. A first pilot could measure it.

### 7.5 What the evaluation must catch

- A confident claim from a stale source.
- Two agreeing sources, one copied from the other.
- Coverage inflated by cards with empty sections.
- A knowledge base that answers questions no move asks.
- The agent's own write-back passing as verification.
- High recall bought by listing everything.
- A verified owner who has left.

## 8. What can be measured on day one

| Measure | Day one, with thin context | Needs more |
|---|---|---|
| Replay recall, by domain and class | Yes. The first run is the baseline, and it will be low | Nothing more |
| Known-answer sets | Yes, on the anchors | Wider as cards are added |
| Facet coverage; share of claims with a resolvable source | Yes, by script | Nothing more |
| Could-not-find rate | Yes, from the first change | A trend needs several changes |
| Verification and response rates | Yes, from the first asks | Nothing more |
| Wait time per platform and gate | Yes: the agent times its own asks | Published lead times |
| Reuse rate | No | The second and third change of the same kind |
| Accuracy by status | Small samples only | Volume |
| Half-life | No | Months |
| Fitness to drive a rule | No | The destination, in shadow mode first |

## 9. A minimum viable knowledge base for a first pilot domain

Pick one domain where several changes of the same kind will run, so reuse has a chance to show. Then:

| Piece | Minimum |
|---|---|
| Anchors | Three to five platforms and gates, chosen with their owners, each with an owner-verified card at the Described level ([07](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0) |
| Capability entries | Only for what the anchors provide and what the fixture's changes needed |
| Obligation references | The domains the screen opens for this kind of change. Each with a link to the authority, when it applies, and who interprets it. Prose triggers are acceptable |
| Owner records | By role, with a channel, for every anchor |
| Provenance | The block and an expiry on every claim, from the first entry |
| Gap path | Could-not-find entries are added to cards and counted |
| Fixture | Two or three recently shipped changes in the domain, re-mapped after the fact (stage 0). More is better |
| Question sets | One per anchor, agreed with its owner |
| Graded sample | Weekly, by owners and validators |

Left out on purpose: lead times as published data (the agent measures its own), calendars as data, capacity, intake as a schema, owners' agents, policy as code. Each has a later stage.

The roadmap gives an illustrative test for moving on. The moves find at least the obligations and dependencies the fixture's own teams list from memory. Every other item the changes turned out to need is either found or on the gap list, so none is missed without a trace. The same source warns that a fixture built too clean teaches nothing about a scattered organisation.

## 10. Open questions

| # | Question | Options | Lean, and what would change it |
|---|---|---|---|
| 1 | **Which kinds of card?** | (a) The seven in the context-layer model. (b) Add a capability entry and split the process card from the gate card. | (b), for the reasons in section 2.1. Drop the capability entry if search alone finds providers as well. |
| 2 | **Provenance per card or per claim?** | (a) Per card. (b) Per claim. (c) Per claim for the fields that drive action; per card for the rest. | (c). It matches the owner-gated core. (b) if the store makes it cheap. Under either, the claims that dependency rows and constraints cite need their own block (section 4.1). |
| 3 | **One knowledge base or one per domain?** | (a) Central. (b) Federated: each owner keeps their cards, under one schema. | (b). Owners have the authority. A central team would become a queue. |
| 4 | **Where do the cards live?** | (a) The existing catalogue, extended. (b) Files in a repository. (c) A new store. | Wherever owners already maintain something, with the card as the joined view. The choice is open in [03, section 1](../define-shaping-and-dependency-agents/03-context-layer-model.md). |
| 5 | **How long before a claim expires?** | (a) One window. (b) A window per kind, set by guess. (c) A window per kind, set by measured half-life. | (b), moving to (c) once the cohort study reports. |
| 6 | **Does a visible "verified on" date change what readers do?** | Unmeasured anywhere in the library. | Test it in the pilot. |
| 7 | **Which past changes make the fixture, and who labels them?** | (a) The teams that shipped them. (b) The owners of the platforms and reviews they touched. (c) Both. | (c). Only the project's owner can choose them. |
