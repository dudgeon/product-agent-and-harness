# The capability knowledge bases: how they are structured and how to tell they are fit for the work

Date: 2026-12-14. Draft for review. Companion to [01-work-steps.md](01-work-steps.md), which sets out the map of the work, the record each change fills and the moves an agent makes on it. Written for the same setting: a large, matrixed, platform-centric, regulated organisation, never named. The running example is the same fictional one: a card issuer lets a parent cap a child's card spending.

An agent can only map a change as well as the organisation is written down. What platforms exist, what each can do, where each stops, what each asks of its users, how to get one changed, which reviews decide and which obligations apply: this is the knowledge the moves consume. Today it sits in catalogues, wikis, tickets and people's heads. Gathered into small, owned, dated cards, it becomes an asset that every change both uses and improves. That is the opportunity.

This document answers two questions. How should that knowledge be structured so the moves can use it? And how would anyone know it is complete enough, right enough and suited to the work?

It builds on the [context-layer model](../define-shaping-and-dependency-agents/03-context-layer-model.md), the [trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), the [dependency taxonomy](../research-dependency-agent/09-dependency-taxonomy.md), the [context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md) and the [staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md). Where they already decide something, this document points and does not repeat.

## 1. What the moves ask of it

Structure follows use. Each move puts a small set of questions to the knowledge base. Those questions decide what a card holds, and later they become the test of whether it is suitable.

| Move | The questions it puts | Where the answer lives |
|---|---|---|
| 2.2 Surface extrinsic requirements | Which obligations does a change like this open? When does each apply? What does it require? Who rules on the edge cases? | Obligation references; gate cards |
| 3.1 Generate candidate solutions | What already does this? What did similar changes use? | Capability entries; platform cards; past records |
| 4.1 Name the capability needs | What is this capability called here? | Capability entries |
| 4.2 Match providers | Who provides it? Is one mandated? Who owns it? | Capability entries; platform and process cards; obligation references |
| 4.3 Test the fit and set the route | Can it do this, at this volume and speed? Where does it stop? What will not bend? | Platform and process cards: what it can do and where it stops |
| 4.4 Read the terms | What must a consumer do? How do you get on, or get it changed? Who may make the change? How long does it take? | Platform and process cards: what it asks, getting on and getting changed; gate cards; lead-time observations |
| Ask an owner | Who answers for this, and through which channel? Has this been asked before? | Owner records; past asks and their answers |
| 5.1, 5.2 Decide | What sets the date? Which limits can move? What was decided last time, and why? | Calendars; lead-time observations; rulings and decision records |
| 6.1 Sequence the plan | When are the release trains, freezes and planning windows? | Calendars on platform and process cards |

## 2. The unit of knowledge

### 2.1 Five kinds of card, three supporting records

| Kind | One per | Holds | Kept by |
|---|---|---|---|
| **Capability entry** | Thing the organisation can do, in neutral terms | Name; synonyms; a one-line definition; the providers; any mandate to use one of them | Whoever keeps the shared vocabulary |
| **Platform card** | Platform or shared capability provider | Five sections: identity and ownership; what it can do and where it stops; what it asks of its users; getting onto it and getting it changed; experience and judgment | The platform's owner |
| **Process card** | Operational process a change must fit into: servicing, disputes, complaints, training | The same five sections, read for a process: identity; what triggers it; what readiness takes; the rules and controls it carries; experience | The process's owner |
| **Gate card** | Review or approval that decides | Whether a person must judge or policy can decide on evidence; when it applies; what it checks; the evidence it wants; the route in; who may not decide | The function that owns the gate |
| **Obligation reference** | Obligation: a law, a policy, a standard, a business rule, a contract term | A link to the authoritative text; when it applies; what it requires, as reusable requirement statements; who interprets it; the gate that checks it; prior rulings | The policy's owner |
| *Owner record* | Subject and role | Role; team; channel; how ownership was established; when it was last confirmed; who succeeds | — |
| *Lead-time observation* | Measured wait | Subject; stage; elapsed working days; measured or estimated. By platform and gate, never by person | — |
| *Ruling or decision record* | Reusable answer or choice | The question; the answer; the reasons; who gave it; whether it generalises | — |

The context-layer model defines seven of these with field-level schemas ([03, section 2](../define-shaping-and-dependency-agents/03-context-layer-model.md)). Two things here are options beyond it.

| Option | For | Against | Lean |
|---|---|---|---|
| A separate **capability entry**, as a thin index over the cards | Matching starts from a neutral need (move 4.1). Without a shared term, the same capability is found under three names or not at all | One more thing to keep; a vocabulary nobody owns goes stale | Add it, thin, and grow it only from needs real changes wrote down |
| A **process card** apart from the gate card | A gate is resolved by a decision. A process is resolved by being ready for it: scripts, training, staffing. The context taxonomy treats processes as their own level | Some reviews are both | Split, as the context taxonomy already does |

### 2.2 Inside a card: claims

A card is a set of **claims**. A claim is one statement, small enough to be true or false, written at the level of a requirement so that the two can be set side by side ([context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md), D2). Limits, times and calendars take a fixed form. Reasons, lessons and rules of thumb stay free text.

The platform card for the fictional authorisation decisioning platform, one claim per section:

| Section | A claim | Form |
|---|---|---|
| Identity and ownership | "Decides every card authorisation. Owned by the authorisation platform team; answers through its product owner." | Fixed |
| What it can do and where it stops | "Evaluates per-card rules at authorisation. Rule inputs: amount, merchant category, channel. A per-card rule cannot carry category exemptions today." | Fixed, at requirement level |
| What it asks of its users | "Any new rule type needs a fraud strategy review before release." | Fixed, linked to the obligation |
| Getting onto it and getting it changed | "The platform team builds all rule changes. No contributions. Requests enter at quarterly planning." | Fixed; the contribution model is one of a short list |
| Experience and judgment | "Teams that asked late in a quarter waited a full cycle." | Free text, with its source |

Three rules keep claims useful.

1. **A negative is a claim.** "No self-service configuration" is knowledge. Write it down.
2. **"Not known" is an entry.** An empty section and a section marked "not known" mean different things. Only the second tells the next reader not to look again.
3. **A card links to the technical documentation and never copies it.** The same goes for policy text: the obligation reference points to the authority and never stands in for it.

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

| Record item | Points at | What rides on the link |
|---|---|---|
| Change profile row | An obligation's "applies when" | Why a domain was opened or closed |
| Extrinsic requirement `R` | An obligation reference | The source and the imposing owner |
| Capability need `CAP` | A capability entry | The match |
| Dependency row `DEP`, constraint `CON` | A card **and the claim relied on**, with the claim's date | The fit call, and what goes stale if the claim changes |
| Ask `A` | An owner record; then, with the answer, the claim it wrote or corrected | Who was asked; where the answer now lives |

Linking to the claim, and not only to the card, is what makes change propagation reach across changes. When a claim is corrected, every open record that relied on it is flagged, and its owner is told why.

Links are plain references: a slug or a stable id. That keeps the knowledge base portable across whatever store holds it ([03, section 2.9](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

## 4. Provenance, ownership, freshness and verification

### 4.1 The block every claim carries

The context-layer model's provenance block, unchanged ([03, section 2.1](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

| Field | Holds |
|---|---|
| Source and source kind | What the claim rests on: an owner's statement, a document, a system of record, ticket history, chat, an inference, an observation |
| Recorded by, on | The agent or person, and the date |
| Status | Provisional · verified · disputed · expired · superseded |
| Verified by, on | A named role, and the date |
| Expires on | After this date it shows as unverified |
| Confidence | The agent's own estimate, kept apart from status |

Status says what a person has done. Confidence says what the agent thinks. An inferred owner at high confidence is still provisional.

### 4.2 Who may verify

Verification counts when it comes from whoever has the right to state the claim: the platform's owner for its limits, the policy's owner for an obligation. A helpful colleague's confirmation is a source and no more ([trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), C2). Ownership is held by role, with a channel, and never as a personal address.

### 4.3 What a move may do with a claim

| Use | Example | Status it needs |
|---|---|---|
| **Read** | Draft a map; propose a candidate; draft an ask | Any, shown with its label |
| **Act** | Send an ask to the owner on the card; let a decision rest on a fit call | Verified for the fields that drive the act: owner, route, limit. Otherwise the record names it as an assumption |
| **Rule** | A policy closes a routine gate from the claim | Destination only: generated from a system of record, or verified and near-complete |

This is where the knowledge base meets the three commitment points in the work-steps document. An ask may be drafted from a provisional owner. It is sent on a verified one, or sent flagged as a guess.

### 4.4 How claims become trusted: a menu

The trust criteria document scores thirteen mechanisms and offers four packages ([04, section 4](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)).

| Package | In short | Strong on | Weak on |
|---|---|---|---|
| Labelled and expiring | Everything enters with a label; age demotes it | Coverage; owner cost | Nothing is ever certainly right |
| Owner-gated core, labelled periphery | Owners verify what drives action; the rest is labelled | Accuracy where it matters | Owners' response rate is the ceiling |
| Derived where possible, curated where not | Generate from systems of record; curate the rest | Freshness | Integration cost; the entries that cause delay are the least derivable |
| Community-maintained | Readers correct and vote | Owner cost | Authority; obsolescence goes unseen |

**Lean: owner-gated core, labelled periphery.** The evidence points one way.

- Stripe trusted its internal documentation only once owners verified it; unverified pages drift out and are archived ([Stripe panel](../../research/sources/stripe-sessions-2024-10x-engineer-panel.md), first-party; [teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)).
- A write-back memory that checks each citation before use lifted a merge rate from 83% to 90% in an A/B test ([GitHub](../../research/sources/github-blog-agentic-memory-copilot.md), first-party).
- Readers notice what is obsolete and rarely fix it: 20.5% of flagged answers were updated ([Zhang et al.](../../research/sources/arxiv-zhang-obsolete-answers-stack-overflow.md), independent).
- Half of engineers do not strongly trust their system of record ([Port](../../research/sources/port-state-of-idp-2025-metadata-trust.md), vendor survey).

The cheapest verifying act is a reviewed date change, requested when a change next needs the claim ([04, section 6.6](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). How long each kind of claim stays true is unmeasured. Owner records are expected to decay fastest.

### 4.5 Who writes

| Option | Evidence | Lean |
|---|---|---|
| Owners write their cards | The agent-ready checklist lets an owner act without waiting ([first move](../research-dependency-agent/06-mvp.md), section 4) | Welcome, never required |
| The agent drafts from sources as a by-product of real work; the owner confirms | No company in the library runs a dedicated context-creation agent. Capture is built into the agents people already use, with a human owner at the point of capture ([teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)) | **The default** |
| A standalone curation agent mines everything | It floods owners with requests that ride on nothing ([maturity model](../research-dependency-agent/05-maturity-model.md), section 5) | Avoid |

## 5. Gaps are entries

What the knowledge base lacks is recorded with the same care as what it holds. Each change's could-not-find list lands on the cards as gap entries.

| Kind of gap | Example | What closes it |
|---|---|---|
| No card | A platform three changes depend on, undescribed | A card, drafted from sources, offered to the owner |
| Missing claim | No statement of whether rules can carry exemptions | The smallest question, riding on a real ask |
| Conflict | The guide says overnight; a recent answer says same day | The owner rules; the loser is superseded; a correction is offered at the source |
| Stale | Past its expiry | A date-change review |
| Owner unknown | The catalogue names a team that was reorganised | Whoever answered the last tickets, confirmed |
| Unmeasured | No lead time for a rule change | The agent's own timing of the next request |

A gap entry says what was sought, where the agent looked, and how many changes have sought it. Counted across changes, gaps become a **demand ledger**: which platform is depended on and illegible, which question owners answer again and again, where the time goes. The ledger reports platforms and gates and never people ([03, section 4.2](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

The loop that closes a gap is the same every time: a gap, an ask, an answer, a provisional claim with the owner as its source, the owner's confirmation, a verified claim. The next change reads the claim and does not ask.

## 6. How the moves query it

**The contract.** Every answer returns the claim, its source, its status and its date. Or it returns "not found", with where it looked. Never a blank, and never a paraphrase with no claim behind it.

| Query shape | Used by | How | Character |
|---|---|---|---|
| **Screen** | 2.2 | Loop over every obligation's "applies when", against the change profile. Exhaustive; no search | Rigid |
| **Look up by term** | 3.1, 4.1, 4.2 | Capability term and synonyms → providers. Fall back to search over raw sources | Rigid, then judgment |
| **Compare** | 4.3, 5.1 | Pull the card's limits; set them beside a requirement's fit criterion | Judgment over retrieved claims |
| **Read the terms** | 4.4, 6.1 | A fixed list of fields per provider: rules, contribution model, intake, lead time, calendar | Rigid |
| **Find precedent** | 1.1, 2.1, 2.2, 4.x | Past records of the same kind of change: what they required and depended on | Judgment |

**Where an answer comes from, in order.**

| Source | Day one | Destination |
|---|---|---|
| The cards | Three to five anchors, owner-verified; thin elsewhere | Every common-path platform, gate and obligation |
| Raw sources: enterprise search, tickets and intake history, catalogues, chat and the directory | The main source. Each finding enters as a provisional claim, so the search is not repeated | A fallback |
| The owner's agent | Absent | Answers within what the owner has said it may answer |

**How much a card must hold depends on which moves lean on it.** The context taxonomy's four levels of readiness say this plainly.

| Level | What exists | Moves it supports |
|---|---|---|
| Listed | Identity and ownership | 3.1, 4.2: finding candidates |
| Described | Adds what it can do, where it stops, what it asks | 4.3, 4.4: checking fit and terms against the written record |
| Conversational | Adds getting it changed, experience, the owner's own questions; passes known-answer tests | Asks answered by the owner's agent |
| Trusted to commit | Passes replay tests; the owner has set what its agent may agree alone | Commitments made agent to agent |

## 7. Evaluating it

Four questions, each with its own test.

| Question | Test | Unit |
|---|---|---|
| **Complete?** Does it hold what real changes needed? | Replay of past changes | Recall of obligations and dependencies |
| **Suitable?** Can each move answer its questions from it? | Known-answer question sets, per move | Share answered correctly, with a source |
| **Correct and fresh?** Is what it says true now? | Owner-graded samples; re-verification; seeded errors | Accuracy by status; staleness; half-life |
| **Growing?** Does use improve it? | Counts from the records and asks | Verification rate; reuse rate; gaps closed |

### 7.1 Completeness: replay real changes

Take changes that have shipped. For each, list what it turned out to require and depend on, with late findings marked. Then ask of every item: did the knowledge base, as it stands, hold the card and the claim that would have surfaced it at the start?

| Measure | How | Read it as |
|---|---|---|
| Recall at card level | Share of the fixture's platforms, processes, gates and obligations that have a card | Is the subject known at all |
| Recall at claim level | Share of the fixture's obligations and dependencies for which a claim would have surfaced the item | Is the right thing written down |
| By obligation domain and by dependency class | The same, split: build, grant, decide, fund, align in time, tell | Where the knowledge base is blind. Expect decide, fund and tell to be weakest ([07](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0) |
| Late-finding recall | Recall on the items the original team found late | The number that matters most: would it have prevented a surprise |
| Facet coverage | Share of a card's required sections with content, or an explicit "none" or "not known" | Is each card whole |
| Could-not-find rate | Gaps per change, over time | Is it filling |

Keep two recalls apart. **Knowledge-base recall** asks whether the knowledge is there, given perfect retrieval. **Move recall** asks whether the move found it. The gap between them says which to fix: the cards or the skill.

Recall alone rewards hoarding. Pair it with a count of cards and claims no change has read.

### 7.2 Suitability: question sets per move

For each move, write the questions it puts (section 1) against each anchor card, and agree the answers with the card's owner. Put the set to the knowledge base on a schedule.

| Move | A question for the fictional authorisation platform | Agreed answer |
|---|---|---|
| 4.2 | Must a card-level spending rule be enforced here, or could the app enforce it? | Here. Mandated by the authorisation standard |
| 4.3 | Can a per-card rule exempt merchant categories? | No, not today |
| 4.4 | Who may build a new rule type, and how is it requested? | The platform team only; at quarterly planning |
| 4.4 | How long from request to a rule in production? | Not known. Unmeasured |
| Ask | Who answers a question about rule inputs? | The platform's product owner, through its intake channel |

Score three things. **Right, with a source.** **Right to abstain:** "not known" where the agreed answer is "not known". A confident wrong answer scores below an honest abstention. **Right grain:** the answer is specific enough to set beside a fit criterion.

Then test end to end. Run the Map moves on the fixture twice, once with the cards and once from raw sources alone. Compare the precision and recall of the dependency rows, and the asks avoided. That difference is what the knowledge base is worth.

### 7.3 Correctness and freshness

The trust criteria document designs these studies in full ([04, section 5](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). The ones a pilot needs:

| Measure | How |
|---|---|
| Accuracy, by status and source kind | Each month the subject's owner grades a sample of claims per kind. That document proposes 30 to 50 per kind. The gap between provisional and verified is the point |
| Authority | Share of verified claims whose verifier holds the right to state them |
| Staleness | Share of claims past expiry |
| Half-life | Freeze a cohort of verified claims; re-verify at 30, 60, 90 and 180 days; count what changed. Sets the expiry per kind |
| Source support | Re-read each claim's source; does it still say so? |
| Seeded errors | Plant known-wrong claims; time their detection, and note who caught them |
| Conflicts | Open conflicts per subject; time to a ruling |

### 7.4 Growth through use

Use is the knowledge base's best test, because every ask is a probe. An owner's answer that contradicts a verified claim is an error found.

| Measure | What it shows |
|---|---|
| Verification rate | Share of proposed claims and cards a named owner confirmed |
| Reuse rate | Share of a new change's dependency rows that came from an earlier change's verified claims |
| Wait time, per platform and gate | The measurement nobody has |
| Questions avoided | Asks not sent because the card answered |
| Gaps closed, and written back | Whether answers reach the cards |
| Corrections accepted at the source | Whether the catalogue and the runbook get fixed too |
| Considerations surfaced in session | What a decision turned on that no card held |

The first three are the numbers the first-move research reports from week one ([06 MVP](../research-dependency-agent/06-mvp.md), section 5). Whether context compounds has been measured nowhere. A first pilot would be the first measurement.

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
| Replay recall, by domain and class | Yes. The first run is the baseline, and it will be low | — |
| Known-answer sets | Yes, on the anchors | Wider as cards are added |
| Facet coverage; share of claims with a resolvable source | Yes, by script | — |
| Could-not-find rate | Yes, from the first change | A trend needs several changes |
| Verification and response rates | Yes, from the first asks | — |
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
| Gap path | Could-not-find entries land on cards and are counted |
| Fixture | Two or three recently shipped changes in the domain, re-mapped after the fact (stage 0). More is better |
| Question sets | One per anchor, agreed with its owner |
| Graded sample | Weekly, by owners and validators |

Left out on purpose: lead times as published data (the agent measures its own), calendars as data, capacity, intake as a schema, owners' agents, policy as code. Each has a later stage.

The roadmap's illustrative test for moving on: the moves find at least the obligations and dependencies that the fixture's own teams list from memory, and the gap list names the rest. One warning from the same source: a fixture built too clean teaches nothing about a scattered organisation.

## 10. Open questions

| # | Question | Options | Lean, and what would change it |
|---|---|---|---|
| 1 | **Which kinds of card?** | (a) The seven in the context-layer model. (b) Add a capability entry and split the process card from the gate card. | (b). Drop the capability entry if matching by search alone finds providers as well. |
| 2 | **Provenance per card or per claim?** | (a) Per card. (b) Per claim. (c) Per claim for the fields that drive action; per card for the rest. | (c). It matches the owner-gated core. (b) if the store makes it cheap. |
| 3 | **One knowledge base or one per domain?** | (a) Central. (b) Federated: each owner keeps their cards, under one schema. | (b). Authority sits with owners. A central team would be a queue. |
| 4 | **Where do the cards live?** | (a) The existing catalogue, extended. (b) Files in a repository. (c) A new store. | Wherever owners already maintain something, with the card as the joined view. The choice is open in [03, section 1](../define-shaping-and-dependency-agents/03-context-layer-model.md). |
| 5 | **How long before a claim expires?** | (a) One window. (b) A window per kind, set by guess. (c) A window per kind, set by measured half-life. | (b), moving to (c) once the cohort study reports. |
| 6 | **Does a visible "verified on" date change what readers do?** | Unmeasured anywhere in the library. | Test it in the pilot. |
| 7 | **Which past changes make the fixture, and who labels them?** | (a) The teams that shipped them. (b) The owners of the platforms and reviews they touched. (c) Both. | (c). Only the project's owner can choose them. |
