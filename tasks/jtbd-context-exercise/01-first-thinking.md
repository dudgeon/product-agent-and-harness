# Jobs to be done and context: first thinking (draft 1)

Working draft for the hothouse. It shows how I'm approaching the work, not the finished wording. Everything here is meant to be argued with.

## The approach in one paragraph

Both exercises hang on one idea: **every job asks questions, and context exists to answer them.** So the job map comes first, and each job lists the questions it has to get answered and who answers them (the person, a general-purpose product advisor agent, a steward agent for a platform or process, or a human expert). The context taxonomy is then worked out from those questions, not from a list of documents someone could write. That's the guard against boiling the ocean: if no job asks for a piece of context, it isn't in scope, and if a job asks something nothing can answer, that's a gap. The hothouse then tests both halves with the leaders: are these the jobs, and is this the context, and how strict should we be about it?

## A pushback on "most jobs are collaboration"

Mostly true, but "collaboration" is too coarse to be useful to the room, and it hides the most interesting part of your design. I'd describe each job by **who leads and who decides**, which gives four shapes rather than one:

| Shape | What it looks like | Example |
|---|---|---|
| **Person leads, agent sharpens** | The person forms the view; the advisor challenges, fills gaps, asks the next question | Framing the goal, choosing concepts |
| **Agent drafts, person settles** | The agent produces the first full version; the person edits and decides | Breaking intent into requirements, the dependency map |
| **Agent to agent, person informed** | The advisor talks to steward agents directly; the person sees the result and is pulled in only when a trade-off or risk call comes up | Most steward dialogues on supported features and edges |
| **Person decides alone** | A call nobody else can make for them | Which goal, which concept goes forward, what risk is accepted |

The third shape is the new one. Once the subject-matter experts are mostly agents and knowledge bases, a large share of the back-and-forth may not involve the PM at all. That's worth putting in front of the leaders directly: it's where the time saving is, and it's also where they'll have the strongest feelings about trust.

A second, smaller pushback: some jobs are clearly agent-led today or soon (finding which platforms and processes a requirement touches; pulling what the organisation already knows about past attempts). Calling them collaborative undersells how much changes.

## Exercise 1: a first cut of the job map

Seven tasks, from a goal to an analysable, validated set of requirements. Tasks 3 to 6 loop: each steward dialogue can send a requirement back to be reshaped, and the shape of the intent can change.

**1. Frame the goal.** Turn a high-level goal into a sharp outcome worth pursuing.
- State the goal, the outcome it should move and how we'd measure it. *Person leads, agent sharpens.*
- Gather what the organisation already knows: past initiatives against this goal, customer signals, data, what was tried and killed. *Agent leads.*
- Challenge the framing: is this the right problem, for whom, and what's the opposing case? *Person leads, agent sharpens.*
- Set the appetite: how big a bet, how much risk, what's off the table. *Person decides.*

**2. Generate and choose concepts.** Widen the field, then narrow to the few worth shaping.
- Generate distinct high-level concepts, including unexpected ones. *Collaborative; either can lead.*
- Rough-check each concept against what exists: is there a platform that already does most of this, and is there an obvious blocker? *Agent leads.*
- Compare concepts on outcome, effort, risk and fit. *Agent drafts, person settles.*
- Choose which concepts to shape. *Person decides.*

**3. Shape the intent, per concept.** Say what will change and why, crisply.
- Write the statement of intent: what changes, for whom, the outcome, the risk accepted, what would prove it wrong, the trade-offs. *Person leads, agent sharpens.*
- Probe for gaps the person hasn't thought of: edge customers, failure cases, unintended effects. *Agent leads, in dialogue.*
- Make it concrete enough to react to: a sketch or a working prototype. *Agent builds, person directs.*

**4. Define the requirements.** Get each feature specific enough to analyse.
- Break the intent into features and requirements. *Agent drafts, person settles.*
- Push each requirement to analysable specificity: states, rules, limits, who's affected, what "done" means. *General advisor leads, in dialogue with the person.*
- Mark what's still assumed versus known. *Agent leads.*

**5. Find what each requirement touches.** Map the dependencies before anyone builds anything.
- Identify the platforms and shared capabilities each requirement relies on or changes. *Agent leads.*
- Identify the operational processes it implicates: servicing, training, complaints, fraud, collections, disclosures. *Agent leads.*
- Identify the rules and obligations that apply. *Agent leads; a person rules on unclear cases.*
- Decide which dependencies need a real conversation and which are routine. *Agent drafts, person settles.*

**6. Consult the stewards.** Validate each requirement with whoever knows the platform or process in depth.
- Ask each platform steward targeted questions: is this supported, where are the edges, what would it take, what's the lead time? *Agent to agent, person informed.*
- Ask each process steward what readiness means for this change: e.g. the servicing process steward on who must be trained, what scripts change, what lead time training needs. *Agent to agent, person informed.*
- Bring in human experts where the answer is ambiguous, the knowledge isn't written down, or there's a real trade-off. *Person leads.*
- Feed answers back: reshape requirements that hit an edge, record what was confirmed. *Agent drafts, person settles.* (Loops to 3 or 4.)

**7. Reconcile and commit.** Pull it together into something others can act on.
- Resolve the trade-offs the dialogues surfaced. *Person decides, agent lays out options.*
- Produce the package: the statement of intent, the requirements, the dependency map, the confirmed answers and the open questions with owners. *Agent drafts, person settles.*
- Decide which concept goes forward, stops, or goes another round. *Person decides.*
- Record what was learned so the next initiative starts from it. *Agent leads.*

**Open on altitude:** seven tasks, about 27 jobs. That may be too fine for a hothouse room and too coarse for designing agents. One option is to show the tasks and one or two jobs each in the room, and keep the full list as a handout.

## Exercise 2: a first cut of the context taxonomy

Three tiers, plus a fourth tier about the context itself.

**Enterprise-wide context** (used across all jobs)
1. **Strategy and outcomes:** goals, the measures that matter and their agreed definitions, current appetite for risk.
2. **Customer and market evidence:** signals, research, segments, complaints; each summary leading back to its source.
3. **Initiative history:** past initiatives, what they set out to do, what shipped or was stopped, why, and what was learned.
4. **Enterprise map:** the catalogue of platforms, shared capabilities and processes; who owns each; how they connect; how typical features have touched them in the past.
5. **Rules and obligations:** policies, standards, regulatory obligations, in a form an agent can apply, with named people to interpret.
6. **Decision heuristics:** how this organisation decides: risk tiers, what counts as high-stakes, what needs which approval, which kinds of change implicate which processes ("impact patterns").

**Per platform or shared capability** (kept by its steward)
- Purpose and boundary: what it is for, what it is not for.
- Supported features and configurations; known edges and limits.
- What's planned or changing.
- How to integrate with it, and what it needs from those who do.
- How to request a change: intake, lead times, who approves.
- Questions it has been asked before, and the answers.
- **The questions the steward should ask** of any incoming requirement.

**Per operational process** (kept by its steward)
- What it does, who runs it, its controls and obligations.
- **What triggers it:** which kinds of change implicate this process.
- What readiness means: the training, scripts, communications or capacity a change needs, and the lead time.
- Past changes it absorbed, and what went wrong.
- The questions the steward should ask.

**About the context itself**
- Standards: what a good platform or process entry must contain, and how prescriptive that is.
- Evals: test questions that prove an entry is good enough ("given this change, does the servicing steward identify the training need?").
- Provenance and status: where each item came from, whether an owner has verified it, when it expires.
- Ownership: who writes, who verifies, who retires.

Two ideas I'd like your reaction to:
- **The steward's question bank is itself context**, maybe the most valuable kind. It's what makes the steward ask much more targeted questions than the general advisor.
- **Evals come from the jobs.** Each job's questions become the test set for the context that's meant to answer them. That gives "adequately supported" a definition: the context passes the questions its jobs ask.

## Exercise 3: the hothouse, first ideas

Aim: leaders leave feeling that the jobs and the context taxonomy are partly theirs, and we leave with their judgment on the hard calls.

**Possible exercises**
1. **Walk back a real initiative.** Each table takes a recent launch and traces where the context came from, what was found late (the servicing training nobody planned for), and who knew it. It grounds everything in their own stories, and it's the best evidence for which context matters.
2. **Mark up the job map.** Leaders add missing jobs, cross out wrong ones, and mark where it hurts today.
3. **Who leads, who decides.** For a handful of jobs, each person places it on the four shapes above; then discuss where they disagree. The disagreements are the output.
4. **Context triage.** For each context category: how much would it help the jobs, and what state is it in today (written and current; scattered; in people's heads; absent)? That shows where to start without boiling the ocean.
5. **Three versions of one entry.** Show the same platform entry written three ways: a strict template, a light template with guidance, and free-form with principles. Leaders choose and say why. A concrete way into the prescriptiveness question.
6. **Who owns it.** For each context category: who writes it, who verifies it, who retires it, and what would make them actually do it.
7. **Pre-mortem.** It's eighteen months on and the context effort failed. Why?

**Discussion questions** (yours, plus a few more)
- How prescriptive should context guidelines be? Where does a strict template help, and where does it kill useful nuance?
- How much must be standardised across platforms and processes, and how much can vary?
- Who owns each kind of context, who verifies it, and what makes owners keep it current when they gain little themselves?
- What counts as evidence and what counts as fact? Who promotes one to the other?
- How do we know context is good enough? Who writes the evals?
- How much can agents create (mined from documents, tickets, meetings) and how much must people write?
- Where must a human expert stay in the loop even when a steward agent exists?
- Are we comfortable with agents talking to agents on our behalf, and what would we need to see first?
- Where do we start: one goal, one platform, one process?
