# Capability knowledge bases

Date: 2026-12-14. Draft for review.

Coding is already scaling, and intent can scale with it. An agent can map a change only as well as the organisation is written down. Today, knowledge of what platforms exist, what each can do, where each stops, what each asks of its users, how to get one changed, which reviews decide and which obligations apply is spread across catalogues, wikis, tickets and people's heads. Gathered into small cards, each with an owner and a date, that knowledge becomes something every change both uses and improves.

This tab is the companion to [01-work-steps.md](01-work-steps.md) (see Overview, How it works, The moves, The record in detail and Earlier work). It uses the same running example of a card issuer letting a parent cap a child's card spending. It answers two questions. How should organisational knowledge be structured so the moves can use it? And how do we tell that it is complete, correct and suitable for the work?

It builds on the [context-layer model](../define-shaping-and-dependency-agents/03-context-layer-model.md), the [trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), the [dependency taxonomy](../research-dependency-agent/09-dependency-taxonomy.md), the [context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md) and the [staged roadmap](../define-shaping-and-dependency-agents/07-staged-roadmap.md). Where those documents already settle a point, this tab links to them instead of repeating it.

## 1. What the moves ask, and how they query

Each move (see The moves) asks the knowledge base a small set of questions. Those questions decide what a card must contain, how the agent queries it, and later how we test whether the knowledge base is fit for the work.

### Questions by move

| Move | What it asks | Where the answer is kept |
|---|---|---|
| 1.1 Capture and restate | Has something like this been done before? What happened? | Past records |
| 2.1 Derive intrinsic requirements | What did similar changes turn out to need? | Past records |
| 2.2 Find extrinsic requirements | Which obligations apply to a change like this? When does each apply? What does it require? Who rules on the edge cases? | Obligation references; gate cards |
| 3.1 Generate candidate solutions | What already does this? What did similar changes use? | Capability entries; platform cards; past records |
| 4.1 Name the capability needs | What is this capability called here? | Capability entries |
| 4.2 Match providers | Who provides it? Is one mandated? Who owns it? | Capability entries; platform and process cards; obligation references |
| 4.3 Test the fit and set the route | Can it do this, at this volume and speed? Where does it stop? What will not bend? | Platform and process cards (what it can do and where it stops) |
| 4.4 Read the terms | What must a consumer do? How do you get on, or get it changed? Who may make the change? How long does it take? | Platform and process cards (what it asks, getting on and getting changed); gate cards; lead-time observations |
| Ask an owner | Who answers for this, and through which channel? Has this been asked before? | Owner records; past asks and their answers |
| 5.1, 5.2 Decide | What sets the date? Which limits can move? What was decided last time, and why? | Calendars; lead-time observations; rulings and decision records |
| 6.1 Sequence the plan | When are the release trains, freezes and planning windows? | Calendars on platform and process cards |
| Back-fill, starting from a platform | What does this platform provide? Which obligations and reviews come with using it? | Platform and process cards; the capability entries, obligations and gate cards they link to |

Most questions run forwards, from a need to a provider. Back-fill (see How it works) runs the other way. When an owner starts from a platform, the agent reads from the platform card to the capabilities it provides, and to the obligations and reviews that come with using it. Links therefore need to work in both directions. Past records are the shared records of earlier changes (see How it works and The record in detail). They are separate from the cards, and the moves read them alongside the cards.

### Query shapes and the answer contract

Every query follows one contract. An answer returns the claim, its source, its status and its date. Otherwise it returns "not found", with where the agent looked. It never returns a blank, and it never returns a paraphrase with no claim behind it.

| Query shape | Used by | How it works | Character |
|---|---|---|---|
| **Screen** | 2.2 | Code loops over every obligation so none is skipped. For each, the agent judges whether its "applies when" fits the change profile, and states why. No search. | Rigid loop; judgment on each trigger |
| **Look up by term** | 3.1, 4.1, 4.2 | Where a shared vocabulary or anchor cards exist, capability term and synonyms resolve to providers. Elsewhere, search over raw sources. | Rigid where the vocabulary exists; judgment elsewhere |
| **Look up by provider** | Back-fill | Platform or process card resolves to the capabilities it provides, then to the obligations and gates it links to. | Rigid where the links exist |
| **Compare** | 4.3, 5.1 | Pull the card's limits and set them beside a requirement's fit criterion. | Judgment over retrieved claims |
| **Read the terms** | 4.4, 6.1 | Read a fixed list of fields per provider (rules, contribution model, intake, lead time, calendar). | Rigid |
| **Find precedent** | 1.1, 2.1, 2.2, 4.x | Read past records of the same kind of change to see what they required and depended on. | Judgment |

### Source order and card readiness

When a move queries the knowledge base, it looks in three places in order.

| Source | Day one | Destination |
|---|---|---|
| **The cards** | Three to five anchors, owner-verified; thin elsewhere | Every common-path platform, gate and obligation |
| **Raw sources** (enterprise search, tickets and intake history, catalogues, chat, directory) | The main source. Each finding enters as a provisional claim so the search is not repeated | A fallback |
| **The owner's agent** | Absent | Answers within what the owner has said it may answer |

How much a card needs to contain depends on which moves use it. The [context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md) sets out four levels of readiness.

| Level | What exists on the card | Moves it supports |
|---|---|---|
| **Listed** | Identity and ownership | 3.1, 4.2 (finding candidates) |
| **Described** | Adds what it can do, where it stops, what it asks | 4.3, 4.4 (checking fit and terms against the written record) |
| **Conversational** (later stage) | Adds getting it changed, experience, the owner's own questions; passes known-answer tests | Asks answered by the owner's agent |
| **Trusted to commit** (later stage) | Passes replay tests; the owner has set what its agent may agree alone | Commitments made agent to agent |

A card's readiness level says which sections exist. Each claim's verification status says how far a move may rely on it (see section 4). A Described card with provisional limits is enough to draft a fit call. Acting on that call needs those claims verified, or the decision must list them as assumptions. The last two levels belong to later stages. No move in The moves relies on an owner's agent yet, and agent-to-agent agreements are outside the current map.

## 2. Structure: cards and claims

### Five kinds of card and three supporting records

| Kind | One per | Contains | Kept by |
|---|---|---|---|
| **Capability entry** | Thing the organisation can do, in neutral terms | Name; synonyms; one-line definition; providers; any mandate to use one of them | Whoever keeps the shared vocabulary |
| **Platform card** | Platform or shared capability provider | Five sections (identity and ownership; what it can do and where it stops; what it asks of its users; getting onto it and getting it changed; experience and judgment) | The platform's owner |
| **Process card** | Operational process a change must fit into (servicing, disputes, complaints, training) | The same five sections, written for a process (identity; what triggers it; what readiness takes; rules and controls that apply; experience) | The process's owner |
| **Gate card** | Review or approval that decides | Whether a person must judge or policy can decide on evidence; when it applies; what it checks; evidence wanted; route in; who may not decide | The function that owns the gate |
| **Obligation reference** | Law, policy, standard, business rule or contract term | Link to the authoritative text; when it applies; what it requires as reusable requirement statements; who interprets it; the gate that checks it; prior rulings | The policy's owner |
| *Owner record* | Subject and role | Role; team; channel; how ownership was established; when last confirmed; who succeeds | Kept with the card it belongs to |
| *Lead-time observation* | Measured wait | Subject; stage; elapsed working days; measured or estimated. Recorded by platform and gate, never by person | Kept with the card it belongs to |
| *Ruling or decision record* | Reusable answer or choice | Question; answer; reasons; who gave it; whether it generalises | Kept with the card it belongs to |

The context-layer model defines seven of these types and their fields ([03, section 2](../define-shaping-and-dependency-agents/03-context-layer-model.md)). This design proposes two additions as leans, pending open question 1 in section 7.

| Option | For | Against | Lean |
|---|---|---|---|
| A separate **capability entry** as a thin index over the cards | Matching starts from a neutral need (move 4.1). Without a shared term, the same capability is listed under three names or missed. | One more item to maintain; a vocabulary nobody owns goes stale. | Add it, keep it thin, and grow it only from needs that real changes recorded. |
| A **process card** separate from the gate card | A gate is resolved by a decision. A process is resolved by operational readiness (scripts, training, staffing). The context taxonomy already treats processes as their own level. | Some reviews involve both. | Split them, as the context taxonomy already does. |

### Inside a card: claims

A card is a set of **claims**. A claim is one statement, small enough to be clearly true or false. It is written at the same level of detail as a requirement, so the agent can compare the two directly ([context taxonomy](../jtbd-context-exercise/04-context-taxonomy.md), D2). Limits, times and calendars go in fixed fields whose exact format is still to be defined. Reasons, lessons and rules of thumb stay free text.

Here is one claim per section from the platform card for the fictional authorisation decisioning platform.

| Section | Sample claim | Form |
|---|---|---|
| Identity and ownership | "Decides every card authorisation. Owned by the authorisation platform team; answers through its product owner." | Fixed |
| What it can do and where it stops | "Evaluates per-card rules at authorisation. Rule inputs: amount, merchant category, channel. A per-card rule cannot include category exemptions today." | Fixed, at requirement level |
| What it asks of its users | "Any new rule type needs a fraud strategy review before release." | Fixed, linked to the obligation |
| Getting onto it and getting it changed | "The platform team builds all rule changes. No contributions. Requests enter at quarterly planning." | Fixed. Contribution model comes from a short list of types, still to be defined |
| Experience and judgment | "Teams that asked late in a quarter waited a full cycle." | Free text, with its source |

Four rules keep claims useful.

1. **A negative is a claim.** "No self-service configuration" is useful knowledge. Write it down.
2. **"Not known" is an entry.** An empty section and a section marked "not known" mean different things. Marking "not known" tells the next reader there is no point searching the same places again.
3. **Link to authoritative text instead of copying it.** A platform card links to technical documentation and never copies it. An obligation reference links to the policy or law and never replaces it.
4. **A changed claim is a new claim.** Any correction or change in meaning is written as a new claim that supersedes the old one. The old claim stays on record, marked superseded, so a closed decision can still show what it relied on. Open records that cite the old claim go stale (see section 3). A minor rewording that keeps the meaning can be edited in place; the card's owner decides which it is.

## 3. Links and gaps

Links are plain references using a slug or a stable id. That keeps the knowledge base portable across storage tools ([03, section 2.9](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

### Card-to-card links

| From | To | Why |
|---|---|---|
| Capability entry | Its provider cards | Matches a neutral need to a term and then to providers |
| Platform or process card | Owner record | Identifies who to ask |
| Platform card | Obligations imposed on consumers; gates on intake | Consuming the platform brings those requirements and reviews with it |
| Process card | Platforms it runs on | Changing the platform changes the process |
| Gate card | Obligations it checks | Screening leads to the right review |
| Obligation reference | Interpreter; gate; prior rulings | Sends edge cases to the right person once |
| Lead-time observation | Subject card | Rolls waits up by platform and gate |
| Any claim | A conflicting claim | Shows disagreement plainly, with both sources |

### Record-to-knowledge-base links

The shared record of a change (see How it works and The record in detail) links into the knowledge base at five places.

| Record item | Points at | Purpose of the link |
|---|---|---|
| Change profile row `PRF` | An obligation's "applies when" trigger | Explains why an obligation domain was opened or closed |
| Extrinsic requirement `R` | Obligation reference | Records the source and the imposing owner |
| Capability need `CAP` | Capability entry | Records the vocabulary match |
| Dependency row `DEP`, constraint `CON` | A card **and the specific claim relied on**, with status and date | Supports the fit call, and marks the item stale if the claim changes |
| Ask `A` | Owner record; then, once answered, the claim it wrote or corrected | Records who was asked and where the answer is now kept |

Pointing `DEP` and `CON` rows at the individual claim makes change propagation work across initiatives. When an owner supersedes a claim, every open change record citing that claim is marked stale, and each change owner sees why.

### Gaps and the demand ledger

What the knowledge base lacks is recorded with the same care as what it contains. Each item on a change's could-not-find list (see The record in detail) is added to the relevant card as a gap entry.

| Kind of gap | Example | What closes it |
|---|---|---|
| **No card** | Three changes depend on an undescribed platform | Draft a card from raw sources and offer it to the owner |
| **Missing claim** | No statement on whether rules can include exemptions | Add the smallest question to a real ask |
| **Conflict** | The guide says overnight; a recent ticket answer says same day | The owner decides; supersede the wrong claim; offer a fix at the source |
| **Stale** | Claim is past its expiry date | Owner reviews and updates the date |
| **Owner unknown** | Catalogue names a team that was reorganised | Confirm ownership with whoever answered recent tickets |
| **Unmeasured** | No lead time recorded for a rule change | Time the next real request |

Each gap entry records what was sought, where the agent looked, and how many changes have asked for it. Aggregated across changes, gap entries form a **demand ledger**: which undescribed platforms many changes hit, which questions owners answer repeatedly, and where waits accumulate. The ledger reports on platforms and gates, never on individuals ([03, section 4.2](../define-shaping-and-dependency-agents/03-context-layer-model.md)).

Every gap closes through the same loop. A change hits a gap, sends an ask, and gets an answer. The agent writes a provisional claim citing the owner's answer, and the owner confirms it to make it verified. The next change reads the verified claim without asking again.

## 4. Trust: provenance, verification and authoring

### Provenance on each claim

We use the provenance block from the context-layer model unchanged ([03, section 2.1](../define-shaping-and-dependency-agents/03-context-layer-model.md)). Whether every claim needs its own block, or only claims that drive action, remains open question 2 in section 7. Under either choice, claims cited by `DEP` and `CON` rows must have their own block so staleness propagation works.

| Field | Contains |
|---|---|
| **Source and source kind** | Basis for the claim (owner statement, document, system of record, ticket history, chat, inference, observation) |
| **Recorded by, on** | The agent or person, and the date |
| **Status** | Provisional · verified · disputed · expired · superseded |
| **Verified by, on** | Named role, and the date |
| **Expires on** | Date after which the claim shows as unverified |
| **Confidence** | The agent's estimate, kept separate from verification status |

Status records what an authorised person has done. Confidence records what the agent estimates. An owner inferred at high confidence is still provisional.

Verification counts only when it comes from the role with the authority to state the claim: the platform owner for platform limits, or the policy owner for an obligation. Confirmation from anyone else counts only as a source ([trust criteria](../define-shaping-and-dependency-agents/04-context-trust-criteria.md), C2). Ownership is always recorded by role and channel, never as a personal address.

### How verification connects to the commitment points

A claim's status governs what a move may do with it, connecting the knowledge base directly to the three commitment points (see How it works).

| Use | Example | Status needed |
|---|---|---|
| **Read** | Draft a map; propose a candidate; draft an ask | Any status, shown with its label |
| **Act** | Send an ask to the owner on a card; let a decision rely on a fit call | Verified for the fields driving the action (owner, route, limit). Otherwise the ask is flagged as a guess, or the decision lists an accepted assumption |
| **Rule** | Policy closes a routine gate automatically from the claim | Destination only (generated from a system of record, or verified and near-complete) |

### How claims become trusted

The trust criteria document scores thirteen mechanisms and groups them into four packages ([04, section 4](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)).

| Package | Summary | Strong on | Weak on |
|---|---|---|---|
| **Labelled and expiring** | Everything enters with a label; age demotes it | Coverage; low owner effort | Nothing is ever certainly right |
| **Owner-gated core, labelled periphery** | Owners verify claims that drive action; the rest are labelled | Accuracy where decisions depend on it | Owner response rate sets the ceiling |
| **Derived where possible, curated where not** | Generate from systems of record; curate the rest | Freshness | Integration cost; slow governance and intake terms are the least derivable |
| **Community-maintained** | Readers correct and vote | Low owner effort | Lacks authority; quiet obsolescence goes unseen |

**Lean: owner-gated core, labelled periphery.** Four findings in the research library support this lean:

- Stripe trusted its internal documentation once owners verified it; unverified pages drift out and are archived ([Stripe panel](../../research/sources/stripe-sessions-2024-10x-engineer-panel.md), first-party; [teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)).
- A write-back memory that checks each citation before use lifted pull-request merge rates from 83% to 90% in an A/B test ([GitHub](../../research/sources/github-blog-agentic-memory-copilot.md), first-party).
- Readers notice obsolete content far more often than they fix it: 20.5% of flagged answers were updated ([Zhang et al.](../../research/sources/arxiv-zhang-obsolete-answers-stack-overflow.md), independent).
- Half of engineers do not strongly trust their internal system of record ([Port](../../research/sources/port-state-of-idp-2025-metadata-trust.md), vendor survey).

The lowest-effort way to re-verify an expired claim is for its owner to review it and update its date when a real change next needs it ([04, section 6.6](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). Nobody has yet measured how long each kind of claim stays true. The trust criteria expect owner records to go stale fastest because a move reorganises teams overnight, though that half-life also awaits pilot measurement ([04, section 1](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)).

### Who writes the cards

| Option | Evidence | Lean |
|---|---|---|
| **Owners write their own cards** | An agent-ready checklist lets willing owners start without waiting ([first move](../research-dependency-agent/06-mvp.md), section 4). | Welcome, never required. |
| **The agent drafts from raw sources during real work; the owner confirms** | No company in our research runs a dedicated context-creation agent. Capture is built into work agents, with human confirmation at capture ([teardown](../competitive-teardown-stripe-knowledge-agents/00-teardown-summary.md)). | **The default.** |
| **A standalone curation agent mines repositories and wikis** | Floods owners with review requests that no active change needs ([maturity model](../research-dependency-agent/05-maturity-model.md), section 5). | Avoid. |

## 5. Evaluating the knowledge base

We evaluate the knowledge base by asking four questions, each with its own test, and by tracking which measures can run on day one with thin context.

| Question | Test | Primary unit |
|---|---|---|
| **Complete?** Does it contain what real changes needed? | Replay of shipped changes | Recall of obligations and dependencies |
| **Suitable?** Can each move answer its questions from it? | Known-answer question sets per move | Share answered right, with a source |
| **Correct and fresh?** Is what it states true today? | Owner-graded samples; cohort re-verification; seeded errors | Accuracy by status; staleness; half-life |
| **Growing?** Does everyday use improve it? | Counts from change records and asks | Verification rate; reuse rate; gaps closed |

### Completeness: replaying shipped changes

Take a fixture of shipped changes, listing what each turned out to require and depend on, with late discoveries marked (see The record in detail). Ask for every item whether the knowledge base contains the card and the claim that would have identified it at the start.

| Measure | How to run it | Available day one? |
|---|---|---|
| **Card and claim recall** | Share of the fixture's platforms, processes, gates and obligations that have a card, and share where a specific claim identifies the requirement or dependency. Split by obligation domain and dependency class (build, grant, decide, fund, align in time, tell). Expect decide, fund and tell to start weakest ([07](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0). | Yes. The first run sets the low baseline. |
| **Late-finding recall** | Recall specifically on items the original delivery team found late. | Yes, once the fixture is labelled. |
| **Facet coverage** | Share of required card sections that have claims, or an explicit "none" or "not known", plus share of claims with a resolvable source. | Yes, by script. |
| **Could-not-find rate** | Gaps recorded per change over time. | Yes from change one; trend needs several changes. |

Separate **knowledge-base recall** (is the claim present, assuming ideal retrieval?) from **move recall** (did the move actually retrieve it?). The gap between the two tells the team whether to improve the cards or the skill. Because listing everything inflates recall, pair recall with the share of cards and claims that no change has ever read.

### Suitability: known-answer sets and end-to-end lift

For each anchor card, write the move questions from section 1 and agree the reference answers with the card's owner. Run the set on a regular schedule.

| Move | Sample question for the authorisation platform | Agreed answer |
|---|---|---|
| 4.2 | Must a card-level spending rule be enforced here, or could the mobile app enforce it? | Here. Mandated by the authorisation standard. |
| 4.3 | Can a per-card rule exempt merchant categories? | No, not today. |
| 4.4 | Who may build a new rule type, and how is it requested? | The platform team only, at quarterly planning. |
| 4.4 | How long from request to a rule in production? | Not known (unmeasured). |
| Ask | Who answers a question about rule inputs? | The platform's product owner, via its intake channel. |

Grade answers on three points: **right with a source**, **right to abstain** (answering "not known" when the agreed answer is "not known"; a confident wrong answer scores lower than an abstention), and **right grain** (specific enough to compare against a requirement's fit criterion). Known-answer sets run on day one for the anchor cards and widen as cards are added.

To measure end-to-end lift, run the Map moves on the fixture twice: once with the cards enabled and once over raw sources alone. Comparing precision, recall and asks avoided shows what the curated cards add beyond search.

### Correctness and freshness

The trust criteria document designs these studies in detail ([04, section 5](../define-shaping-and-dependency-agents/04-context-trust-criteria.md)). None of the maturity metrics below can run in full on day one; they need volume or elapsed months.

| Measure | How to run it | When it starts |
|---|---|---|
| **Accuracy by status and source kind** | Each month, owners grade a sample of claims (30 to 50 per kind). Compare provisional accuracy against verified accuracy. | Small samples on day one; full samples with volume. |
| **Authority and source support** | Check the share of verified claims confirmed by an authorised role, and re-read cited sources to confirm they still support the claim. | Weekly samples from day one. |
| **Staleness and half-life** | Count claims past expiry. Freeze a cohort of verified claims and re-verify at 30, 60, 90 and 180 days to set empirical expiry windows per claim kind. | Staleness by script; half-life takes months. |
| **Seeded errors and conflicts** | Plant known-wrong claims in a test run to time detection and see who catches them. Track open conflicts per card and time to ruling. | During pilot testing. |
| **Fitness to drive a rule** | Test whether automated gate closure matches human reviewers. | Destination only, in shadow mode first. |

### Growth through everyday use

Real work tests the knowledge base continuously because every ask checks a claim. When an owner's answer contradicts a verified claim, use has caught an error.

| Measure | What it shows | Available day one? |
|---|---|---|
| **Verification and response rates** | Share of proposed claims and cards that a named owner confirms. | Yes, from the first asks ([06 MVP](../research-dependency-agent/06-mvp.md), section 5). |
| **Wait time per platform and gate** | Elapsed time on asks, timed by the agent. Nobody has this baseline today. | Yes, from the first asks; replaces published lead times until measured. |
| **Reuse rate** | Share of a change's dependency rows satisfied by verified claims from earlier changes. | Needs the second and third change of the same kind. |
| **Questions avoided and gaps closed** | Asks not sent because a verified card answered them; gap entries closed and written back. | After the first few changes in a domain. |
| **Upstream fixes and off-card considerations** | Corrections accepted back into source catalogues or runbooks; decision factors raised in session that no card mentioned. | Tracked qualitatively from pilot start. |

No source in the research library has measured whether organisational context compounds across changes. A pilot in one domain can measure it directly.

### Failure modes the evaluation must catch

- A confident claim drawn from a stale source.
- Two agreeing sources where one silently copied the other.
- Facet coverage inflated by cards with blank or boilerplate sections.
- Cards that answer trivia no move ever asks.
- The agent's own write-back counted as human verification.
- High recall achieved by dumping whole documents into cards.
- A verified claim whose owner role has since been reorganised or vacated.

## 6. First pilot: minimum viable knowledge base

Choose one domain where several changes of a similar kind will run soon, giving reuse a fair chance to show up. Keep the starting footprint small.

| Piece | Minimum for pilot launch |
|---|---|
| **Anchor cards** | Three to five platforms and gates chosen with their owners, each verified at the Described level ([07](../define-shaping-and-dependency-agents/07-staged-roadmap.md), stage 0) |
| **Capability entries** | Entries only for what the anchors provide and what the fixture changes needed |
| **Obligation references** | Only the domains that screening opens for this kind of change, each with a link to authority, prose "applies when" triggers, and an interpreter |
| **Owner records and provenance** | Role and channel for every anchor; full provenance block and expiry date on every claim from entry one |
| **Gap path** | Could-not-find items written to cards and counted in the demand ledger |
| **Evaluation kit** | Two or three recently shipped changes re-mapped as the fixture (more is better, and avoid cleaning them up so much that they hide scattered reality); one owner-agreed question set per anchor; weekly owner grading of a small sample |

Leave out on purpose for stage 0: published lead-time tables (let the agent time its own asks), structured release calendars, team capacity data, formal intake schemas, owners' agents and policy-as-code. Each belongs to a later stage on the roadmap.

The staged roadmap gives a clear mark for moving past the pilot baseline: the moves find at least the obligations and dependencies that the fixture teams recall from memory, and every remaining as-delivered item is either found or logged on the gap list so nothing goes missing silently.

## 7. Open questions

| # | Question | Options | Lean, and what would change it |
|---|---|---|---|
| 1 | **Which kinds of card?** | (a) The seven in the context-layer model. (b) Add a capability entry and split the process card from the gate card. | **(b)**, for the reasons in section 2. Drop the capability entry if search over cards matches providers just as reliably. |
| 2 | **Provenance per card or per claim?** | (a) Per card. (b) Per claim. (c) Per claim for fields that drive action; per card for the rest. | **(c)**, matching the owner-gated core, or **(b)** if storage makes per-claim blocks cheap. Under either, claims cited by `DEP` and `CON` rows must keep their own block (see sections 3 and 4). |
| 3 | **One knowledge base or federated by domain?** | (a) Central team maintains one store. (b) Federated: each owner keeps their cards under one shared schema. | **(b)**. Owners have the authority to verify; a central team becomes a queue. |
| 4 | **Where do the cards live?** | (a) Extend the existing service catalogue. (b) Files in a repository. (c) A new store. | Keep data wherever owners already maintain something, with the card as a joined view. Left open in [03, section 1](../define-shaping-and-dependency-agents/03-context-layer-model.md). |
| 5 | **How long before a claim expires?** | (a) One global window. (b) One window per claim kind, set by estimate. (c) One window per claim kind, set by measured half-life. | **(b)** at launch, moving to **(c)** once the cohort study in section 5 reports. |
| 6 | **Does showing a "verified on" date change reader behaviour?** | Unmeasured in the research library. | Test it during the pilot. |
| 7 | **Which past changes form the fixture, and who labels them?** | (a) The delivery teams that shipped them. (b) Owners of the platforms and gates they touched. (c) Both together. | **(c)**. Selecting the changes requires the project's sponsor. |
