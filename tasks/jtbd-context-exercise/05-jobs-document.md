# From goal to validated requirements: the jobs to be done

## The seven tasks

The work runs from a product manager's high-level goal to a set of requirements that have been checked against the platforms and operational processes they touch. It has seven tasks.

| Task | What it does | Ends with |
|---|---|---|
| **1. Frame the goal** | Turns a broad goal into an outcome worth pursuing | An outcome with a measure, what is already known, and the appetite for risk |
| **2. Generate and choose concepts** | Widens the field of answers, then narrows it | A few concepts chosen for shaping |
| **3. Shape the intent** | Turns each concept into a commitment someone could disagree with | Statement of intent, walked journey, change profile |
| **4. Define the requirements** | Makes each feature specific enough to analyse | Requirements an owner could answer yes, no or at a cost |
| **5. Find what each requirement touches** | Maps platforms, processes, data, approvals and dates from the written record | Owned dependency map, list of gaps, questions for each owner |
| **6. Consult the capability and process owners** | Validates each requirement with whoever knows the platform or process in depth | Confirmed answers, reshaped requirements, readiness needs |
| **7. Reconcile and commit** | Settles the trade-offs and decides | One package others can act on, and a decision to commit, stop or go another round |

Tasks 3 to 6 loop. What an owner says often sends a requirement, or the intent itself, back to be reshaped.

## Who acts

- **Person:** the person carrying the idea. Usually a product manager, though not always.
- **Advisor:** a general-purpose product advisor agent. It knows how good product work is done and roughly how the organisation fits together.
- **Capability and process owners:** one for each platform, shared capability and operational process. Most of the time the advisor reaches an owner through the owner's agent and knowledge base, which know the area in depth and ask sharper questions than the advisor can.
- **Human experts:** needed where knowledge is unwritten, a rule is unclear, or there is a real trade-off.

Each job is marked with who leads it:

| Label | Meaning |
|---|---|
| **Person leads** | The person forms the view; agents challenge it and fill gaps |
| **Agent drafts, person settles** | An agent produces the first full version; the person edits and decides |
| **Agent to agent** | The advisor works directly with the owners' agents; the person sees the outcome and is called in for trade-offs and risk |
| **Person decides** | A call only the person can make |

## The jobs in each task

**1. Frame the goal**
- 1.1 Define the outcome: turn the goal into an outcome with a measure, a target customer and a time frame. *Person leads.*
- 1.2 Start from what is known: gather past initiatives, customer signals and data, each linked to its source. *Agent drafts, person settles.*
- 1.3 Test the framing: argue for other customer groups, other causes and other ways to move the measure. *Person leads.*
- 1.4 Set the appetite: state the size of the bet, the acceptable risk and what is excluded. *Person decides.*

**2. Generate and choose concepts**
- 2.1 Widen the field: generate several distinct concepts, including ones that break from current patterns. *Person leads.*
- 2.2 Rough-check each concept: check at a high level against the platforms, capabilities and processes it would rely on. *Agent drafts, person settles.*
- 2.3 Choose what to shape: compare on outcome, effort, risk and fit, and pick a few. *Person decides.*

**3. Shape the intent** (for each concept)
- 3.1 Agree the concept
- 3.2 Learn from past changes
- 3.3 Spell out the bet
- 3.4 Decide who it is for and who it is not
- 3.5 Walk the experience
- 3.6 Hunt for gaps
- 3.7 Profile the change
- 3.8 Set scope and trade-offs
- 3.9 Write and test the statement of intent

**4. Define the requirements**
- 4.1 Derive requirements from the journey
- 4.2 Pin each requirement down
- 4.3 Cover exceptions and failures
- 4.4 Add organisational requirements
- 4.5 Add operational and measurement needs
- 4.6 Make requirements testable
- 4.7 Surface conflicts and scope costs
- 4.8 Check completeness

**5. Find what each requirement touches**
- 5.1 Translate requirements into capabilities
- 5.2 Find candidate providers
- 5.3 Check published platform limits
- 5.4 Find affected operational processes
- 5.5 Find data sources and terms
- 5.6 Find triggered approvals and reviews
- 5.7 Find capacity, funding and calendar constraints
- 5.8 Assign owners and log gaps
- 5.9 Assemble the map and prepare questions

**6. Consult the capability and process owners**
- 6.1 Validate with capability owners: the advisor puts each requirement to the capability owner's agent, which asks its own questions and confirms what is supported, what needs a change and how long it takes. *Agent to agent.*
- 6.2 Establish readiness with process owners: the advisor puts in-scope requirements to the process owner's agent, which returns what readiness requires, with owners and dates. *Agent to agent.*
- 6.3 Bring in human experts: take unwritten knowledge, unclear rules and trade-offs to the right person, with the context assembled. *Person leads.*
- 6.4 Feed the answers back: reshape requirements that hit an edge and record each confirmed answer. *Agent drafts, person settles.*

**7. Reconcile and commit**
- 7.1 Resolve the trade-offs: lay out the options and consequences, and make the call. *Person decides.*
- 7.2 Assemble the package: intent, requirements, dependency map, confirmed answers and open questions, each with an owner. *Agent drafts, person settles.*
- 7.3 Commit, stop or go another round: decide, and record the reasons. *Person decides.*
- 7.4 Leave the next initiative better off: write new edges, confirmed answers and patterns back into shared context. *Agent drafts, person settles.*

---

## Double-clicking on tasks 3 to 5

The rest of this document goes a level deeper on tasks 3, 4 and 5. They are where a concept becomes specific enough to check, and where most of the conversation between the person and the advisor happens. Capability and process owners, and other human experts, appear in task 6, so in these three tasks the advisor works only from written records, including what owners have published.

Each job below states a problem, the activity that solves it, the steps, what it produces, and a line from one running example.

**Running example (fictional).** A retail bank wants more existing customers to borrow from it rather than a competitor. Concept: show a personal-loan offer on the app home screen to customers likely to qualify, tapping through to a pre-filled application.

---

## Task 3. Shape the intent

A concept is a sentence. An intent is a commitment someone could disagree with: what changes, for whom, to what end, and what would prove it wrong.

### 3.1 Agree the concept

*Problem:* A short phrase means different things to the person, colleagues and agent, and nobody notices until late.

*Activity:* Agree one description of the concept before working on it. **Person leads.**

- Advisor restates who sees what, where, and what happens next; person corrects it.
- Person names what is deliberately left open.

*Produces:* One-paragraph description; list of deliberate open items.

*Example:* The restatement mentions a personalised rate. The person corrects it to a representative rate for version one.

### 3.2 Learn from past changes

*Problem:* What similar changes needed and what caught them out is scattered across old files and memories.

*Activity:* Find the closest precedents and what they ended up needing. **Agent drafts, person settles.**

- Advisor searches past changes in the same channel, product or customer action, noting late additions and their causes.
- Person confirms which precedents are genuinely comparable.

*Produces:* Short list of comparable changes, what they needed and what surprised them.

*Example:* Three past in-app offers surface. One requested marketing wording approval in week seven, delaying launch by a month.

### 3.3 Spell out the bet

*Problem:* The reasoning linking concept to goal stays in someone's head, so nobody can test it.

*Activity:* Write down the chain of beliefs from concept to outcome, and what would break it. **Person leads.**

- Person states the chain of customer behaviour; advisor retrieves existing evidence and marks each link as evidenced or believed.
- Person sets the measure, baseline, target, and the result that proves the bet wrong.

*Produces:* The bet in a few sentences, measure, target, and stop condition.

*Example:* The belief is that customers borrow elsewhere from low awareness. Advisor finds survey evidence of low awareness, but none that awareness leads to applications; that link is marked "believed".

### 3.4 Decide who it is for and who it is not

*Problem:* Vague terms like "eligible customers" hide hard choices and risks around exclusions.

*Activity:* Define target customers, excluded customers, and people affected indirectly. **Person leads.**

- Person describes the target group; advisor sizes it from data and shows boundary cases.
- Advisor suggests exclusions from precedents; person settles exclusions and names indirect groups like frontline staff.

*Produces:* Sized target group, exclusions with reasons, indirect groups.

*Example:* Target: current account holders of a year or more with no loan, about 400,000 people. Excluded: customers in arrears, flagged as vulnerable, or opted out of marketing.

### 3.5 Walk the experience

*Problem:* Ideas are pictured on the happy path, leaving blank the failures and edge paths where most requirements hide.

*Activity:* Walk the full experience, including unhappy paths, and prototype key moments. **Agent drafts, person settles.**

- Advisor drafts the journey from trigger to every end state, adding paths where customers ignore, abandon, get declined or phone in.
- Advisor prototypes key screens; person reacts and corrects the journey.

*Produces:* Step-by-step journey with all end states; screen prototypes.

*Example:* The walk exposes an unmentioned path: a customer taps the offer, applies, and is declined. The journey must show what happens next.

### 3.6 Hunt for gaps

*Problem:* Unusual customers, failures and side effects on other products surface late when they cost most.

*Activity:* Probe the concept systematically until its gaps are named. **Agent drafts, person settles.**

- Advisor asks one question at a time across standard probes (unusual cases, failures, misuse, side effects), offering a best guess and why it matters.
- Person answers, or assigns an open question.

*Produces:* Handled edge cases; owned open questions.

*Example:* "On a joint account where one holder qualifies, who sees the offer? Guess: only the qualifying holder, as the other may have opted out of marketing."

### 3.7 Profile the change

*Problem:* Nobody knows early on which organisational rules, platforms and processes this type of change triggers.

*Activity:* Answer fixed questions about the nature of the change to guide tasks 4 and 5. **Agent drafts, person settles.**

- Advisor answers from the intent and journey: does it message customers, make decisions, use customer data, move money or change price, treat groups differently, use a model, touch a channel with its own rules, use a third party, alter operations, or need measuring?
- Advisor records yeses, nos with reasons, and unknowns; person confirms.

*Produces:* Change profile with yes, no plus reason, or open question per line.

*Example:* Yes to customer messaging, customer data and differential treatment. "Uses a model?" becomes an open question because it alters the review burden.

### 3.8 Set scope and trade-offs

*Problem:* Scope drifts and trade-offs get made by default in the detail later.

*Activity:* Decide what is in, out and later, and state accepted risks. **Person decides.**

- Advisor uses precedents and the profile to show the cost of scope options and propose the smallest testable version.
- Person sets in, out and later, and names accepted risks.

*Produces:* In, out and later list; accepted trade-offs with reasons.

*Example:* "Pre-approved" implies a credit decision and heavy review. The person picks "you may be eligible" for version one, accepting a lower response rate.

### 3.9 Write and test the statement of intent

*Problem:* Decisions stay scattered across chat logs or buried in long documents.

*Activity:* Write a one-page intent and test it on a fresh reader. **Person leads.**

- Advisor drafts one page covering change, audience, measure, accepted risk, stop condition and trade-offs; person edits.
- A fresh agent with no context reads it back to expose gaps.

*Produces:* One-page statement of intent.

*Example:* The fresh agent assumes the offer shows on every app open. The person adds: once per visit, hidden for 30 days if dismissed.

---

## Task 4. Define the requirements

A change has two sets of requirements: what the person wants it to do, and what the organisation requires of any change like it. This task finds both early. A requirement says what must be true, not who makes it true; that is task 5.

### 4.1 Derive requirements from the journey

*Problem:* An intent is too coarse to check against platforms, while requirements written from memory miss steps or add things that serve no purpose.

*Activity:* Turn each journey step into required behaviours. **Agent drafts, person settles.**

- Advisor writes one requirement per behaviour across all paths, linking each to the bet and flagging any that serve none of it.
- Person cuts, merges and adds.

*Produces:* Initial requirements list linked to journey steps.

*Example:* Twelve draft requirements. "Save offer for later" serves no part of the bet, so the person moves it to "later".

### 4.2 Pin each requirement down

*Problem:* Vague words like "eligible" stop platform owners saying whether they can support a need.

*Activity:* Define every term until an owner could answer yes, no or at a cost without first asking what was meant. **Person leads.**

- Advisor checks audience, trigger, placement, data and freshness, rules, volume, frequency, states and response time, asking one question at a time with a guess.
- Person answers or marks an assumption.

*Produces:* Exact requirements and recorded assumptions.

*Example:* "Eligible" becomes: current account for 12+ months, no missed payments in six months, no loan, no marketing opt-out, no vulnerability flag. Real-time versus overnight check is left open until platform limits are known.

### 4.3 Cover exceptions and failures

*Problem:* Leaving missing data, outages or mid-journey changes undefined forces engineers to guess.

*Activity:* State what happens when each requirement cannot run normally. **Agent drafts, person settles.**

- Advisor lists failure modes and proposes behaviours; person settles customer-facing ones.

*Produces:* Exception and failure behaviour per requirement.

*Example:* If eligibility cannot be calculated, show nothing. If a customer misses a payment, hide the offer from the next day.

### 4.4 Add organisational requirements

*Problem:* Marketing, privacy, fairness, accessibility and record-keeping rules apply automatically, yet nobody knows them all early.

*Activity:* Turn applicable rules for every flagged profile area into requirements, or record why none apply. **Agent drafts, person settles.**

- Advisor looks up rules for each "yes" on the profile, writing sourced requirements or recording "none, because" with a reason.
- Person reviews; ambiguities are marked for named experts in task 6.

*Produces:* Sourced organisational requirements; reasons where areas have none.

*Example:* Added: financial marketing sign-off, marketing opt-out suppression, accessibility compliance, and a record of who saw the offer and why. Whether the text is a promotion or service message goes to an expert.

### 4.5 Add operational and measurement needs

*Problem:* Measurement, frontline support and the means to switch a change off belong to nobody and get remembered after launch.

*Activity:* State what is needed to measure, support and reverse the change. **Agent drafts, person settles.**

- Advisor proposes requirements for measurement, staff visibility, and pausing or withdrawing the change; person confirms.

*Produces:* Measurement, support and control requirements.

*Example:* Log views, taps, applications and approvals per customer. Show offer history to contact-centre staff. Allow switch-off within an hour.

### 4.6 Make requirements testable

*Problem:* Loose requirements cannot be tested, verified by experts, or given safely to coding agents.

*Activity:* Put every requirement into one checkable format. **Agent drafts, person settles.**

- Advisor writes each as a single statement with a test, source, confirmer, and status (confirmed, assumed, open).

*Produces:* Uniform requirements list.

*Example:* "Never show the offer to opted-out customers. Test: 1,000 opted-out test profiles see nothing. Source: marketing consent policy. Confirmer: privacy office. Status: assumed."

### 4.7 Surface conflicts and scope costs

*Problem:* Requirements from different sources clash, or quietly trigger heavy compliance burdens.

*Activity:* Expose contradictions and expensive obligations so scope can be cut deliberately. **Agent drafts, person decides.**

- Advisor flags clashes and shows cheaper alternatives for heavy requirements; person resolves clashes and cuts scope.

*Produces:* Conflict-free requirements; recorded scope calls.

*Example:* Predictive targeting triggers formal model review; fixed rules do not. The person picks fixed rules for version one.

### 4.8 Check completeness

*Problem:* Authors miss their own blind spots until gaps cause late surprises.

*Activity:* Audit the set before task 5 relies on it. **Agent drafts, person settles.**

- Advisor verifies every profile line is addressed and every requirement has a source, test and confirmer.
- A fresh agent lists missing items; advisor logs open questions with owners and blockers; person decides whether to proceed.

*Produces:* Checked requirements, open-questions log, decision to proceed.

*Example:* The audit catches a missing retention period for the record of who saw the offer. It is added.

---

## Task 5. Find what each requirement touches

A dependency is anything the change needs that the team does not control: building, access, approval, funding, dates, or unwritten knowledge. Working solely from written records, this task maps dependencies so task 6 conversations are few and sharp.

### 5.1 Translate requirements into capabilities

*Problem:* Customer-facing requirements do not name the underlying capabilities they rely on.

*Activity:* State in neutral terms what the organisation must be able to do for each requirement. **Agent drafts, person settles.**

- Advisor breaks requirements into neutral capabilities and groups shared ones; person checks.

*Produces:* Capability list linked to requirements.

*Example:* Showing the offer to eligible customers needs five capabilities: audience selection, consent check, vulnerability check, home-screen placement, and dismissal suppression.

### 5.2 Find candidate providers

*Problem:* Teams rebuild capabilities or pick familiar platforms because they miss existing shared services.

*Activity:* Match each capability to existing platforms and mandatory standards. **Agent drafts, person settles.**

- Advisor searches platform maps, flags mandatory systems, and lays out reuse, extend or build choices; person settles or defers to task 6.

*Produces:* Candidate providers per capability, with choices flagged.

*Example:* Marketing and decisioning platforms both select audiences, but standards mandate the decisioning platform for customer decisions.

### 5.3 Check published platform limits

*Problem:* Naming a platform does not prove it supports the specific need, and documentation ages.

*Activity:* Compare requirements against each platform's published description. **Agent drafts, person settles.**

- Advisor checks published capabilities, limits, onboarding and whether the team already uses the platform, marking each need as supported, unsupported, unclear or conflicting, with source dates.

*Produces:* Sourced match status per requirement and candidate.

*Example:* The description says the home-screen system runs eligibility overnight, settling 4.2, but the page is 14 months old: marked "unclear; confirm with the owner".

### 5.4 Find affected operational processes

*Problem:* Features land unannounced on contact centres, complaints, collections and branches.

*Activity:* Identify every operational process the change touches. **Agent drafts, person settles.**

- Advisor applies known patterns and walks the journey to spot where stuck customers land in operations, noting probable needs from published material; person adds any it missed.

*Produces:* Implicated operational processes with triggers and probable needs.

*Example:* Four processes: contact-centre briefing, complaints (declined after an offer), collections (confirming arrears exclusion), and lending team capacity.

### 5.5 Find data sources and terms

*Problem:* System access does not grant permission to use someone else's data for a new purpose.

*Activity:* Identify required data, its owners, and its usage rules. **Agent drafts, person settles.**

- Advisor lists data items, holders, sensitivity, freshness and permitted uses, flagging novel uses.

*Produces:* Data list with holders, terms and flagged new uses.

*Example:* Customer care updates the vulnerability flag weekly. Using it to suppress marketing looks new and is flagged for a ruling.

### 5.6 Find triggered approvals and reviews

*Problem:* Sign-offs and their lead times get discovered late, dictating the launch date.

*Activity:* Check published rules to see which reviews apply and what they take. **Agent drafts, person settles.**

- Advisor checks review thresholds, recording required evidence, deciders, wait times, exemptions, and reusable past sign-offs.

*Produces:* Applicable reviews with evidence, deciders and waits; reasons for exemptions.

*Example:* Financial promotion sign-off applies (ten working days), plus a privacy assessment, because existing data is put to a new use. Model review is ruled out (fixed rules).

### 5.7 Find capacity, funding and calendar constraints

*Problem:* Other teams' backlogs and release freezes derail plans when spotted late.

*Activity:* Map external team effort, budgets, release calendars and sequencing. **Agent drafts, person settles.**

- Advisor identifies external work, release cadences, freezes and regulatory dates, sequencing what waits on what.

*Produces:* External capacity and budget needs; dated sequence.

*Example:* Fortnightly app releases freeze in late December. For a 1 March launch, wording must enter approval by early February.

### 5.8 Assign owners and log gaps

*Problem:* Dependencies with no owner stall, ownership records go stale, and some facts were never written down.

*Activity:* Name a sourced owner for every dependency and list every missing or conflicting record. **Agent drafts, person settles.**

- Advisor assigns owners with source dates, proposes likely owners where records are stale, and logs unfound items and contradictions.

*Produces:* Owned dependencies; list of missing or conflicting records.

*Example:* The listed complaints owner left last year; advisor proposes the team that answered recent queries. Unfound: how lending plans capacity.

### 5.9 Assemble the map and prepare questions

*Problem:* Meeting on every dependency stalls work; meeting on none invites surprises.

*Activity:* Consolidate the map, triage items, and batch sharp questions for task 6. **Agent drafts, person settles.**

- Advisor maps requirements, dependencies, owners and confidence, sorting items into settled from records, routine request, or needing conversation.
- Advisor batches specific questions per owner or expert, feeds altered requirements back to task 4, and person reviews.

*Produces:* Dependency map, triaged list, batched questions per owner.

*Example:* Of 23 dependencies, 11 are settled, 5 are routine requests, and 7 need conversations with four owners (home-screen content, decisioning, contact-centre readiness, complaints) and one human expert on promotion rules.