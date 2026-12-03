# From goal to validated requirements: the jobs, and the context they need

*Draft 2. Part 1 is written in full at the altitude Geoff asked for; Parts 2 and 3 carry over from draft 1, tightened, and are next in line for a rewrite.*

## Why this matters

Coding agents can now build a change far faster than most organisations can say clearly what the change should be. The opportunity is to scale the work upstream at the same pace: finding the right problems, shaping intent, and checking each requirement against the platforms and operations it touches. Much of that checking today relies on knowing whom to ask. This document sets out the jobs involved, from a goal to a set of validated requirements, and the context agents and people would need to do those jobs well.

## Who does the work

- **The person carrying the idea.** Usually a product manager, though not always. They hold the thesis and make the calls.
- **A product advisor agent.** A general-purpose partner. It knows how good product work is done and roughly how the organisation fits together. It sharpens thinking, drafts, and knows whom to ask.
- **Steward agents.** One for each platform, shared capability and operational process. Each knows its area in depth: what is supported, where the edges are, what a change needs in order to be ready. A steward asks much more targeted questions than the advisor can.
- **Human experts.** Needed where knowledge isn't written down, a rule is unclear, or there's a real trade-off to make.

The work is mostly collaborative, but "collaborative" covers four different arrangements, and the differences matter:

| Arrangement | What it looks like |
|---|---|
| **Person leads** | The person forms the view; agents challenge it and fill gaps |
| **Agent drafts, person settles** | An agent produces the first full version; the person edits and decides |
| **Agent to agent** | The advisor works directly with steward agents; the person sees the outcome and is called in only for trade-offs and risk |
| **Person decides** | A call only the person can make |

The third arrangement is new. When most subject-matter expertise is held by agents, much of the back-and-forth no longer needs the person in the room.

## Part 1. The jobs

Seven tasks. Each job pairs a problem with the activity that solves it. Tasks 3 to 6 loop: what a steward says often sends a requirement, or the intent itself, back to be reshaped.

### 1. Frame the goal

**1.1 Define the outcome**
*Problem:* A goal like "grow small-business deposits" is too broad to act on. Work starts before anyone agrees what success would look like.
*Activity:* Turn the goal into an outcome with a measure, a target customer and a time frame. **Person leads.**

**1.2 Start from what's already known**
*Problem:* Most goals have been pursued before. Past attempts, the reasons they stopped and what customers said along the way sit scattered across documents and people's memories.
*Activity:* Gather prior initiatives, customer signals and data related to the goal, with each finding linked to its source. **Agent drafts, person settles.**

**1.3 Test the framing**
*Problem:* The first framing of a goal usually reflects who raised it, not where the opportunity is largest.
*Activity:* Argue the other side: other customer groups, other causes, other ways to move the same measure. **Person leads.**

**1.4 Set the appetite**
*Problem:* Without stated limits, concepts are judged against unspoken assumptions about size, risk and what's off the table.
*Activity:* State how big a bet this is, how much risk is acceptable, and what's excluded. **Person decides.**

### 2. Generate and choose concepts

**2.1 Widen the field**
*Problem:* Teams tend to settle on the first plausible answer, often the one closest to what already exists.
*Activity:* Generate several distinct concepts, including ones that break from current patterns. **Person leads.**

**2.2 Rough-check each concept against what exists**
*Problem:* Concepts are often chosen before anyone knows whether an existing platform already does most of the work, or whether an obvious blocker stands in the way.
*Activity:* Check each concept at a high level against the platforms, capabilities and processes it would rely on. **Agent drafts, person settles.**

**2.3 Choose what to shape**
*Problem:* Shaping every concept in depth is costly; shaping only one invites sunk-cost attachment.
*Activity:* Compare concepts on outcome, effort, risk and fit, then pick the few worth shaping. **Person decides.**

### 3. Shape the intent (for each concept)

**3.1 State the intent**
*Problem:* Long documents bury what will change, and why, under boilerplate that restates standing rules.
*Activity:* Write a short statement of intent: what will change, for whom, the outcome it should move, the risk accepted, what would prove it wrong, and the trade-offs. **Person leads.**

**3.2 Find what's missing**
*Problem:* The person carrying an idea sees it from one angle. Edge customers, failure cases and side effects surface late, when they cost most.
*Activity:* Probe the intent with targeted questions until the gaps are named. **Agent drafts, person settles.**

**3.3 Make it concrete**
*Problem:* People react to words differently. A described idea gets agreement that falls apart once people see it.
*Activity:* Build a sketch or working prototype that others can react to. **Agent drafts, person settles.**

### 4. Define the requirements

**4.1 Break the intent into requirements**
*Problem:* An intent can be clear and still too coarse for anyone to check against a platform or process.
*Activity:* Break the intent into features and requirements, each tied back to the outcome. **Agent drafts, person settles.**

**4.2 Make each requirement specific enough to analyse**
*Problem:* "Customers can waive the fee" can't be checked. Which customers, through which channel, with what limits, and who approves exceptions?
*Activity:* Work through each requirement in dialogue with the advisor until its states, rules, limits and definition of done are explicit. **Person leads.**

**4.3 Separate what's known from what's assumed**
*Problem:* Assumptions written as facts go unchallenged until they break something.
*Activity:* Mark each requirement's assumptions and the evidence behind it. **Agent drafts, person settles.**

### 5. Find what each requirement touches

**5.1 Map the platforms and shared capabilities**
*Problem:* Nobody holds the whole map. Dependencies on shared services are found during build, or after launch.
*Activity:* For each requirement, identify the platforms and shared capabilities it relies on or would change. **Agent drafts, person settles.**

**5.2 Map the operational processes**
*Problem:* A customer-facing change nearly always lands on operations: servicing, complaints, fraud, collections, disclosures. Those teams often find out last.
*Activity:* For each requirement, identify which operational processes it implicates. **Agent drafts, person settles.**

**5.3 Map the rules and obligations**
*Problem:* Policies and regulatory obligations are numerous and mostly unstructured. A missed one causes late rework or worse.
*Activity:* Identify the rules that apply to each requirement; a person rules on unclear cases. **Agent drafts, person settles.**

**5.4 Decide where real conversations are needed**
*Problem:* Treating every dependency as a meeting stalls the work; treating none of them that way invites surprises.
*Activity:* Sort dependencies into those that are routine and those that need a steward or expert conversation. **Agent drafts, person settles.**

### 6. Consult the stewards

**6.1 Validate with platform stewards**
*Problem:* A general view of a platform misses its edges: unsupported cases, limits, lead times, changes already planned.
*Activity:* The advisor puts each relevant requirement to the platform's steward, which asks its own targeted questions and confirms what's supported, what would need a change, and how long it would take. **Agent to agent.**

**6.2 Establish operational readiness with process stewards**
*Problem:* The advisor may know a servicing process exists but not what a given change requires of it: who must be trained, which scripts change, how much lead time is needed.
*Activity:* The advisor puts in-scope requirements to the process steward, which asks the questions its process needs answered and returns what readiness requires, with owners and dates. **Agent to agent.**

**6.3 Bring in human experts where agents run out**
*Problem:* Some knowledge was never written down, some rules are ambiguous, and some answers are trade-offs, not facts.
*Activity:* Take those specific questions to the right person, with the context already assembled. **Person leads.**

**6.4 Feed the answers back**
*Problem:* Steward answers that sit in a thread don't change the requirements, and the same question gets asked again next time.
*Activity:* Reshape requirements that hit an edge, record each confirmed answer, and loop back to tasks 3 or 4 where needed. **Agent drafts, person settles.**

### 7. Reconcile and commit

**7.1 Resolve the trade-offs**
*Problem:* Steward dialogues surface conflicts (a lead time against a launch date, a platform limit against the outcome) that no agent should settle alone.
*Activity:* Lay out the options and their consequences, and make the call. **Person decides.**

**7.2 Assemble the package**
*Problem:* Without a single package, the people building and approving the change each work from a different version.
*Activity:* Bring together the statement of intent, the requirements, the dependency map, the confirmed answers and the open questions, each with an owner. **Agent drafts, person settles.**

**7.3 Commit, stop, or go another round**
*Problem:* Ideas drift on without a clear decision, and stopped ideas leave no trace of why.
*Activity:* Decide, and record the decision and its reasons. **Person decides.**

**7.4 Leave the next initiative better off**
*Problem:* Each initiative rediscovers the same constraints and asks stewards the same questions.
*Activity:* Write what was learned back into shared context: new edges, confirmed answers, patterns of which changes touch which processes. **Agent drafts, person settles.**

## Part 2. The context the jobs need (carried over from draft 1)

The principle: every job asks questions, and context exists to answer them. If no job asks for a piece of context, it is out of scope; if a job asks something nothing answers, that's a gap.

**Enterprise-wide**
1. Strategy and outcomes: goals, measures and their agreed definitions, appetite for risk.
2. Customer and market evidence: signals, research and complaints, with summaries linked to their sources.
3. Initiative history: what was tried, what shipped or stopped, why, and what was learned.
4. The enterprise map: platforms, shared capabilities and processes; who owns each; how they connect; how past features touched them.
5. Rules and obligations: policies, standards and regulatory obligations in a form agents can apply, with named people to interpret them.
6. Decision heuristics: risk tiers, what needs which approval, and which kinds of change implicate which processes.

**For each platform or shared capability**
Purpose and boundary; supported features and known edges; planned changes; how to integrate; how to request a change and how long it takes; past questions and answers; the questions the steward should ask of any new requirement.

**For each operational process**
What it does and its controls; which kinds of change trigger it; what readiness requires (training, scripts, communications, capacity) and its lead time; past changes and what went wrong; the questions the steward should ask.

**About the context itself**
Standards for what a good entry contains; evals that prove an entry answers the questions its jobs ask; where each item came from, who verified it, and when it expires; who writes, verifies and retires it.

## Part 3. Questions for the room (carried over from draft 1)

- How prescriptive should context guidelines be, and where does a strict template lose useful nuance?
- How much must be standardised across platforms and processes, and how much can vary?
- Who owns each kind of context, who verifies it, and what keeps it current when the owner gains little?
- What counts as evidence and what counts as fact, and who promotes one to the other?
- How do we know context is good enough, and who writes the evals?
- How much context can agents create from existing material, and how much must people write?
- Where must a human expert stay involved even when a steward agent exists?
- What would we need to see before trusting agents to consult each other on our behalf?
- Where do we start: one goal, one platform, one process?
