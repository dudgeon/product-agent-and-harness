# Tasks 3 to 5, expanded (draft 3)

## How to read this

Each task is broken into jobs. Each job has a problem, the activity that solves it, the steps inside the activity, what it produces, and a line from one running example.

**The running example (fictional).** A retail bank's goal is for more of its existing customers to take their personal loan from the bank, not from a competitor. The concept chosen for shaping: show a personal-loan offer on the home screen of the bank's app, to customers likely to qualify, with a tap-through to a pre-filled application.

**Who acts in each step**
- **Person:** the person carrying the idea.
- **Advisor:** the general-purpose product advisor agent.
- Steward agents and human experts don't appear until task 6. In tasks 3 to 5 the advisor works only from what is written down, including what the stewards have published about their areas.

**What each task hands to the next**

| Task | Starts with | Ends with |
|---|---|---|
| 3. Shape the intent | A concept in a sentence or two | A statement of intent, a walked journey, and a profile of what kind of change this is |
| 4. Define the requirements | The intent, journey and profile | A set of requirements, each specific enough that a steward could answer "yes", "no" or "at a cost" without first asking what was meant |
| 5. Find what each requirement touches | The requirements | A dependency map with an owner on every item, a list of what couldn't be found, and the questions to take to each steward |

---

## Task 3. Shape the intent

A concept is an idea in a sentence. An intent is a commitment someone could disagree with: what will change, for whom, what it should achieve and what would show it was wrong.

### 3.1 Agree what the concept is

*Problem:* A concept lives as a phrase ("loan offer on the home screen"). The person, their colleagues and the agent each picture something different, and nobody finds out until much later.

*Activity:* Get one agreed description of the concept before working on it. **Person leads.**

- Advisor restates the concept in a short paragraph: who sees what, where, and what they can do next.
- Person corrects it until it matches what they mean.
- Person names what is deliberately undecided, so it isn't mistaken for an oversight.

*Produces:* A one-paragraph description and a list of things left open on purpose.

*Example:* The restatement says "customers see a personalised rate". The person corrects it: no personalised rate in the first version, only a representative one.

### 3.2 Learn from changes like this one

*Problem:* Similar changes have been made before. What they needed, and what caught them out late, is scattered across old documents and people's memories, so each team rediscovers it.

*Activity:* Find the closest past changes and what they ended up needing. **Agent drafts, person settles.**

- Advisor searches past initiatives for the same kind of change: same channel, same product, same customer action.
- Advisor pulls out what each one needed, with special attention to what was added late and why.
- Person says which precedents really are comparable.

*Produces:* A short list of comparable past changes, each with what it needed and what surprised it.

*Example:* Three past in-app offers are found. In one, approval of the marketing wording was only requested in week seven and delayed the launch by a month.

### 3.3 Spell out the bet

*Problem:* A concept is a solution. The reasoning that connects it to the goal usually stays in someone's head, so nobody can test it or tell later whether it worked.

*Activity:* Write down the chain of beliefs that leads from the concept to the outcome, and what would break it. **Person leads.**

- Person states the chain: customers will do this, because of that, which moves the measure.
- Advisor asks for the evidence behind each link and retrieves what exists.
- Advisor marks each link as backed by evidence or simply believed.
- Person sets the measure, the starting point, the size of change expected, and what result would prove the bet wrong.

*Produces:* The bet in three or four sentences, the measure and target, and the result that would stop it.

*Example:* The belief is that customers borrow elsewhere because they don't know the bank lends. The advisor finds survey evidence for low awareness but none showing awareness leads to applications. That link is marked "believed".

### 3.4 Decide who it is for, and who it is not

*Problem:* Phrases like "eligible customers" hide the hardest choices. Who is left out matters as much as who is included, and often carries the most risk.

*Activity:* Define the people the change is for, the people it must not reach, and the people it affects indirectly. **Person leads.**

- Person describes the target group in plain terms.
- Advisor sizes the group from available data and shows who falls just inside and just outside.
- Advisor proposes exclusions that similar changes used.
- Person decides the exclusions, and names anyone affected indirectly, such as staff who will take the calls.

*Produces:* A target group with a size, a list of exclusions with reasons, and a list of others affected.

*Example:* Target: customers with a current account for a year or more and no existing loan, about 400,000 people. Excluded: customers behind on payments, customers flagged as vulnerable, and anyone who has opted out of marketing.

### 3.5 Walk the experience from start to finish

*Problem:* An idea is pictured at its best moment: the customer sees the offer and taps. What happens before, after and when things go wrong is left blank, and that is where most requirements come from.

*Activity:* Walk the whole experience, including the unhappy paths, and make the key moments concrete. **Agent drafts, person settles.**

- Advisor drafts the journey step by step, from what triggers it to every way it can end.
- Advisor adds the paths nobody describes first: the customer ignores it, is declined, abandons halfway, or phones to ask about it.
- Advisor builds a sketch or working prototype of the key screens.
- Person reacts to the prototype and corrects the journey.

*Produces:* A step-by-step journey with all its end states, and a prototype of the main moments.

*Example:* The walk shows a path nobody had mentioned: a customer taps, applies and is declined. They were shown an offer and then refused, and the journey has to say what they see next.

### 3.6 Hunt for what the concept skipped

*Problem:* The person carrying an idea sees it from one angle. Unusual customers, failure cases and side effects on other products surface late, when they cost the most to handle.

*Activity:* Question the concept systematically until its gaps are named. **Agent drafts, person settles.**

- Advisor works through a standard set of probes: unusual customers, things failing, misuse, effects on other products and other measures.
- Advisor asks one question at a time, each with its own best guess and why the answer matters.
- Person answers, or marks the question as open with someone to answer it.

*Produces:* A list of cases the concept must handle, and a list of open questions with owners.

*Example:* "A joint account has two holders and only one qualifies. Who sees the offer? My guess is only the holder who qualifies. It matters because the other holder may have opted out of marketing."

### 3.7 Profile the change

*Problem:* Nobody yet knows what kind of change this is in the organisation's eyes. That determines which rules, platforms and operational processes will come into play, and it is usually discovered one reviewer at a time.

*Activity:* Answer a fixed set of questions about the nature of the change, which later tasks use to decide where to look. **Agent drafts, person settles.**

- Advisor answers each question from the intent and journey. Does the change show or say anything to customers? Make a decision about a customer? Use customer data? Move money or change a price? Treat groups of customers differently? Use a model? Touch a channel with its own rules? Involve an outside company? Change how an operational team works? Need measuring?
- Each "yes" marks an area that tasks 4 and 5 must examine. Each "no" is recorded with its reason.
- Person confirms the answers. Anything the advisor couldn't answer becomes a question.

*Produces:* A profile of the change: a yes, a no with a reason, or an open question against each line.

*Example:* Yes to showing something to customers, using customer data and treating groups differently. "Uses a model?" can't be answered from the concept and becomes the first open question, because the answer changes how much review the change needs.

### 3.8 Set the scope and accept the trade-offs

*Problem:* Scope grows or shrinks without anyone deciding. Trade-offs get made by default, by whoever handles the detail later.

*Activity:* Decide what's in, what's out and what's later, and say which risks and trade-offs are accepted. **Person decides.**

- Advisor lays out the scope choices and what each appears to bring with it, using the precedents and the profile.
- Advisor proposes the smallest version that would still test the bet.
- Person decides what's in, out and later, and states the risk they accept.

*Produces:* An in, out and later list, and the trade-offs accepted, each with its reason.

*Example:* Saying "you're pre-approved" would mean a credit decision has been made, which brings far more review than "you may be eligible". The person chooses "you may be eligible" for the first version and accepts a lower response rate.

### 3.9 Write the statement of intent and test it on a fresh reader

*Problem:* The thinking so far is spread across a conversation. Long documents bury it. Others need something short that they can hold the work to.

*Activity:* Write the statement of intent and check that someone new understands it the same way. **Person leads.**

- Advisor drafts one page from the work so far: what will change, for whom, the outcome and measure, the risk accepted, what would prove it wrong, and the trade-offs.
- Person edits it until it is theirs.
- A second agent with no knowledge of the conversation reads it and says it back; any difference is a gap to fix.

*Produces:* A one-page statement of intent.

*Example:* The fresh reader assumes the offer appears every time the app opens. The intent hadn't said how often, so the person adds: once per visit, hidden for 30 days if dismissed.

---

## Task 4. Define the requirements

A change carries two sets of requirements. The first is what the person wants it to do. The second is what the organisation requires of any change of this kind, whoever proposes it. The first set gets written early. The second is usually found late, one reviewer at a time. This task finds both at the start.

A requirement says what must be true. It doesn't say which platform or team will make it true; that is task 5.

### 4.1 Derive the requirements from the journey

*Problem:* A clear intent is still too coarse to check against a platform or a process. Requirements written from memory miss steps and include things that serve no purpose.

*Activity:* Turn each step of the journey into the behaviours the change must have. **Agent drafts, person settles.**

- Advisor writes one requirement per behaviour, step by step along the journey, including each unhappy path.
- Advisor ties each requirement to the part of the bet it serves, and flags any that serve none.
- Person removes, merges and adds.

*Produces:* A first list of requirements, each linked to a journey step.

*Example:* Twelve draft requirements. One, "customers can save the offer for later", serves no part of the bet. The person moves it to "later".

### 4.2 Pin each requirement down

*Problem:* "Show the offer to eligible customers" can't be analysed. No platform owner could say whether they support it, because every important word is undefined.

*Activity:* Work through each requirement until its terms are exact. This is the longest conversation between the person and the advisor. **Person leads.**

- Advisor checks each requirement against the same points: which customers exactly; what triggers it; where it appears; what data it uses and how fresh that must be; the rule applied; how many and how often; what states it moves through; how fast it must respond.
- Advisor asks about each undefined point, one question at a time, with a guess.
- Person answers, or marks the point as an assumption.
- The requirement is specific enough when a steward could answer "yes", "no" or "at a cost" without first asking what was meant.

*Produces:* Requirements with exact terms, plus the assumptions made along the way.

*Example:* "Eligible" becomes: current account for 12 months or more, no missed payments in six months, no existing loan, not opted out of marketing, not flagged as vulnerable. The advisor asks whether this is checked when the customer opens the app or worked out overnight. The person doesn't mind either way, so it is recorded as "either; decide when we know what the platforms can do".

### 4.3 Cover the exceptions and failures

*Problem:* Requirements describe what happens when everything works. What should happen when data is missing, a service is down or a customer's situation changes halfway is left for an engineer to guess.

*Activity:* For each requirement, state what must happen when it can't proceed normally. **Agent drafts, person settles.**

- Advisor lists the ways each requirement can fail or meet an unusual case.
- Advisor proposes the behaviour for each one.
- Person settles the ones that affect customers.

*Produces:* Exception and failure behaviour for each requirement.

*Example:* If eligibility can't be worked out for a customer, no offer is shown. A customer who misses a payment after seeing the offer stops seeing it from the next day.

### 4.4 Add what the organisation requires of any change like this

*Problem:* Rules on marketing, privacy, fairness, accessibility, record-keeping and complaints apply whether or not anyone mentions them. No single person knows them all, so they surface late.

*Activity:* For every area the profile marked, find the rules that apply and turn them into requirements, or record why none apply. **Agent drafts, person settles.**

- Advisor takes each "yes" in the profile and looks up the rules for that area and when they apply.
- Advisor writes a requirement for each rule that applies, naming its source.
- Where no rule applies, advisor records "none, because" with the reason. Silence is not allowed.
- Person reviews. Anything unclear is marked for a named expert to rule on in task 6.

*Produces:* Requirements the organisation imposes, each with its source, and a reason for every area found not to apply.

*Example:* Added: the wording must be approved as financial marketing; customers who opted out of marketing never see the offer; the screen meets the accessibility standard; a record is kept of which customers were shown the offer and why. Whether the wording counts as a promotion or a service message is unclear and is marked for the expert.

### 4.5 Add what it takes to run it and measure it

*Problem:* Requirements about operating the change (what staff need to see, how it is switched off, how success is measured) belong to no one and tend to be remembered after launch.

*Activity:* State what must be true for the change to be supported, measured and reversed. **Agent drafts, person settles.**

- Advisor proposes requirements for measurement: what is recorded so the bet can be judged.
- Advisor proposes requirements for support: what staff must be able to see and say.
- Advisor proposes requirements for control: how the change is paused or withdrawn.
- Person confirms.

*Produces:* Requirements for measurement, support and control.

*Example:* Views, taps, applications and approvals are recorded for each customer. A contact-centre agent can see whether a caller was shown the offer. The offer can be switched off within an hour.

### 4.6 Write each requirement so it can be checked

*Problem:* Loosely written requirements can't be tested, can't be confirmed by an expert, and can't be handed to a coding agent with any confidence.

*Activity:* Give every requirement the same form. **Agent drafts, person settles.**

- Advisor writes each requirement as one statement.
- Advisor adds the test that would show it has been met.
- Advisor records where it came from (the person, a rule or a precedent) and who can confirm it.
- Advisor marks it as confirmed, assumed or open.

*Produces:* A requirements list in one consistent form.

*Example:* "The offer is never shown to a customer with an active marketing opt-out. Test: 1,000 opted-out test customers, none shown the offer. Source: marketing consent policy. Confirmed by: privacy office. Status: assumed until confirmed."

### 4.7 Surface the conflicts and the cost of each scope choice

*Problem:* Requirements gathered from different sources contradict one another. Some requirements bring heavy obligations with them, and nobody sees the price until it is paid.

*Activity:* Find contradictions and duplicates, and show which choices bring which obligations, so scope can be cut on purpose. **Agent drafts, person decides.**

- Advisor compares requirements against one another and against the rules they cite.
- Advisor shows, for each expensive requirement, what it brings with it and what a cheaper alternative would be.
- Person resolves each conflict and makes the scope calls.

*Produces:* A requirements list with no contradictions, and a record of each scope decision.

*Example:* Choosing the audience with a predictive model would bring a formal model review. Choosing it with fixed rules would not. The person chooses fixed rules for the first version.

### 4.8 Check the set is complete

*Problem:* A requirements list always looks finished to the people who wrote it. Gaps show up later, as surprises.

*Activity:* Test the set before anyone relies on it. **Agent drafts, person settles.**

- Advisor checks that every line of the profile ended in requirements or in a reason.
- Advisor checks that every requirement has a source, a test and someone who can confirm it.
- A second agent with no knowledge of the conversation reads the set and lists what it can't find.
- Advisor lists the open questions, each with an owner and whether it blocks progress.
- Person decides whether the set is ready for task 5.

*Produces:* A checked requirements list, an open-questions list, and the person's decision to proceed.

*Example:* The check fails on record-keeping: the profile marked it, but no requirement says how long the record of who saw the offer must be kept. It is added.

---

## Task 5. Find what each requirement touches

A dependency is anything the change needs that the team doesn't control. This task works from what is already written down. It doesn't yet ask anyone anything; the conversations are task 6. Its purpose is to make those conversations few and precise.

A useful way to sort dependencies is by what someone else has to do: build or change something, give access to something, approve something, pay for or prioritise something, line up a date, or tell us something nobody wrote down.

### 5.1 Translate each requirement into the capabilities it needs

*Problem:* Requirements are written in the customer's terms and platforms are described in their own. Nobody translates between them, so a requirement's reliance on shared services goes unnoticed.

*Activity:* For each requirement, state what the organisation must be able to do to meet it. **Agent drafts, person settles.**

- Advisor breaks each requirement into the capabilities it needs, in neutral terms.
- Advisor groups the requirements that need the same capability.
- Person checks the translation.

*Produces:* A list of capabilities needed, each linked to its requirements.

*Example:* "Show the offer only to eligible customers" needs five capabilities: selecting an audience, checking marketing consent, checking the vulnerability flag, placing content on the home screen, and hiding it after dismissal.

### 5.2 Find what already provides each capability

*Problem:* The same capability often exists in several places, or exists where nobody on the team knows to look. Teams rebuild what exists, or pick the provider they've heard of.

*Activity:* Identify the existing platforms and shared capabilities that could provide each one. **Agent drafts, person settles.**

- Advisor searches the organisation's map of platforms and capabilities for candidates.
- Advisor notes where a particular platform is mandatory.
- Where there is more than one candidate, or none, advisor lays out the choice: reuse, extend or build.
- Person makes the choice or leaves it open for task 6.

*Produces:* One or more candidate providers for each capability, with any choices flagged.

*Example:* Two systems can select an audience: the marketing platform and the decisioning platform. Company standards say decisions about customers go through the decisioning platform. That is recorded as the candidate.

### 5.3 Check each candidate against what is written down

*Problem:* Finding the right platform isn't the same as knowing it can do the job. Its published description may confirm the need, contradict it, say nothing, or be out of date.

*Activity:* Compare each requirement with what the platform's own material says, and record how well it matches. **Agent drafts, person settles.**

- Advisor reads each candidate's published description: what it supports, its limits, how to get onto it.
- Advisor marks each requirement against it as supported, not supported, unclear or conflicting, with the source and its date.
- Advisor checks whether the team already uses the platform or would be new to it.

*Produces:* A match status for each requirement and candidate, with sources.

*Example:* The home-screen content system's description says eligibility is worked out overnight. That would settle the question left open in 4.2, but the description is 14 months old, so the status is "unclear; confirm with the steward".

### 5.4 Find the operational processes the change lands on

*Problem:* A customer-facing change nearly always lands on operational teams: the contact centre, complaints, fraud, collections, branches. Nothing links a feature to the processes it affects, so those teams find out last.

*Activity:* Identify each operational process the change implicates, and why. **Agent drafts, person settles.**

- Advisor uses the profile and known patterns ("any new message to customers means contact-centre staff must be briefed") to list the processes involved.
- Advisor walks the journey again, asking at each step who in operations would deal with a customer who got stuck there.
- Advisor notes, for each process, what triggered it and what it will probably need, as far as its published material says.
- Person adds processes the patterns missed.

*Produces:* A list of implicated processes, each with its trigger and probable needs.

*Example:* Four processes: contact-centre briefing and training (customers will call about the offer); complaints (declined after being shown an offer); collections (they need to know their customers are excluded); and the lending team's capacity to handle more applications.

### 5.5 Find the data it needs and the terms it comes with

*Problem:* Data belongs to someone, and comes with conditions on how it may be used. Having access to a system isn't the same as being permitted to use its data for this purpose.

*Activity:* Identify each piece of data the requirements rely on, who holds it, and the terms. **Agent drafts, person settles.**

- Advisor lists the data each requirement uses.
- Advisor finds who holds each item, how sensitive it is, how fresh it is, and what use is permitted.
- Advisor flags any use that looks new.

*Produces:* A list of data needed, with its holder, its terms and any new uses flagged.

*Example:* The vulnerability flag is held by the customer-care team and updated weekly. Using it to hide marketing looks like a new use and is flagged for a ruling.

### 5.6 Find the approvals and reviews it triggers

*Problem:* Reviews are discovered when someone asks "has this been through...?" Each has its own conditions, evidence and waiting time, and those waits often decide the launch date.

*Activity:* Work out which reviews and sign-offs apply, by their own published conditions. **Agent drafts, person settles.**

- Advisor checks the change against each review's conditions.
- Where a review applies, advisor records the evidence it wants, who decides, and the usual wait.
- Where it doesn't apply, advisor records the condition that rules it out.
- Advisor checks whether a similar decision has been made before and could be reused.

*Produces:* A list of reviews that apply, with evidence needed, decider and wait, and reasons for those that don't.

*Example:* Approval of the marketing wording applies and usually takes ten working days. A privacy assessment applies, because existing data is being put to a new use. Model review doesn't apply: fixed rules, no model.

### 5.7 Find the money, capacity and dates it relies on

*Problem:* Another team's work has to fit into that team's plan, and releases follow calendars the feature team doesn't set. These are rarely written against the feature until they cause a delay.

*Activity:* Identify where the change needs someone else's time or budget, and which dates constrain it. **Agent drafts, person settles.**

- Advisor identifies work other teams would have to do and whether it is in their plans.
- Advisor finds the release dates, freezes and planning windows that apply.
- Advisor notes outside dates, such as a rule coming into force.
- Advisor puts the dependencies in order and shows what waits on what.

*Produces:* A list of capacity and funding needs, and a sequence with dates.

*Example:* The app ships every two weeks and is frozen for the second half of December. Working backwards from a 1 March launch, the wording has to go for approval by early February.

### 5.8 Put an owner on every dependency, and list what could not be found

*Problem:* A dependency with no named owner is nobody's job. Ownership records go stale, sources disagree, and some things were never written down.

*Activity:* Name an owner for every item, with the evidence, and record every gap. **Agent drafts, person settles.**

- Advisor names the owner or steward of each dependency, with the source and how recent it is.
- Where the record is old or the owner has moved on, advisor proposes a likely owner and marks it unconfirmed.
- Advisor lists everything it looked for and couldn't find, and every place two sources disagree.

*Produces:* An owner against every dependency, and a list of what couldn't be found.

*Example:* The complaints process lists an owner who left last year. The advisor proposes the team that answered the last three questions about it. Could not find: any description of how the lending team plans its capacity.

### 5.9 Assemble the map and decide where a conversation is needed

*Problem:* Treating every dependency as a meeting stalls the work. Treating none of them that way invites surprises. Without a single view, nobody can tell which is which.

*Activity:* Bring everything into one map, sort it, and prepare the questions for task 6. **Agent drafts, person settles.**

- Advisor assembles the map: each requirement, what it relies on, what someone else must do, the owner, and how sure we are.
- Advisor sorts each dependency as settled from the record, routine to request, or needing a conversation.
- Advisor drafts the specific questions for each steward or expert, grouped so that each is approached once.
- Advisor sends back to task 4 any requirement the mapping has already changed.
- Person reviews the sorting and the questions.

*Produces:* A dependency map, a sorted list, and the questions for each steward.

*Example:* Of 23 dependencies, 11 are settled from the record, 5 are routine requests and 7 need a conversation. Those seven go to four stewards (home-screen content, decisioning, contact-centre readiness, complaints) and one human expert, on whether the wording counts as a promotion.
