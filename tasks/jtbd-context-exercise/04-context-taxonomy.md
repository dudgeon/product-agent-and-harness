# The context the jobs need

The companion to [the jobs to be done](06-jobs-document.md). Job numbers refer to that document's eight tasks.

## The idea behind the taxonomy

Every job asks questions. Context exists to answer them. That gives three rules for deciding what context to create:

1. **If no job asks for it, we don't create it.** This is what stops the effort from becoming "document everything".
2. **If a job asks something that nothing can answer, that is a gap**, and it gets a named owner.
3. **The questions the jobs ask become the tests for the context.** An entry is good enough when it answers the questions put to it.

Context sits at four levels:

| Level | What it covers | Who keeps it |
|---|---|---|
| **A. Enterprise-wide** | What is true across the organisation: direction, customers, history, the map, the rules, how decisions are made, how good product work is done | Central functions and the product organisation |
| **B. Each platform or shared capability** | What one platform does, where its edges are, what it asks of its users, how to get changes made, and what experience has taught | The capability owner, with their agent |
| **C. Each operational process** | What one process does, which changes affect it, what readiness takes, what rules it carries, and what experience has taught | The process owner, with their agent |
| **D. Context about the context** | How every item is labelled, what a good entry contains, how entries are tested, and who keeps them alive | Whoever runs the context effort |

The advisor agent works mainly from level A, plus a shallow read of B and C. An owner's agent works from the full depth of its own entry at B or C. That difference in depth is why it asks sharper questions than the advisor.

**The running example (fictional).** A bank wants to show a personal-loan offer on the home screen of its app. Level B examples use the **home-screen content platform**, the system that places messages and offers on the app's home screen. Level C examples use **contact-centre change readiness**, the process that briefs and trains customer service staff before a change goes live.

---

## A. Enterprise-wide context

Seven categories.

### A1. Direction and appetite

What the organisation is trying to achieve and how much risk it will take to get there.

| Facet | What it holds | Example |
|---|---|---|
| Goals and priorities | Current goals for the organisation and each product area; what has been deprioritised | "Grow lending to existing customers" is a stated priority for the year |
| Measures and definitions | The agreed definition of each measure, its current level, and where it is reported | "Loan application started" means the first page was submitted, not merely opened |
| Risk appetite | What kinds of risk are acceptable and what is off the table | No credit marketing to customers in financial difficulty |
| Size of bet | What counts as a small, medium or large bet, and who can approve each | A change under a set cost that can be reversed within a day is approved by the area lead |

*Serves:* 1.1 Define the outcome, 1.4 Set the appetite, 2.3 Choose what to shape, 3.3 Spell out the bet, 3.8 Set scope and trade-offs.
*Test questions:* What measure defines this goal, and what is it today? Would this concept fall outside our risk appetite, and under which statement?

### A2. Customers and evidence

What is known about customers, with a trail back to where it came from.

| Facet | What it holds | Example |
|---|---|---|
| Segments and definitions | The agreed customer groups, how each is defined, and how big each is | "Established current-account customers": 12 months or more, 2.1 million people |
| Signals | Complaints, reasons for calls, app feedback and behaviour data, summarised, with each summary linked to its source | "Didn't know you offered loans" appears in 6% of loan-related call notes |
| Research library | Past studies: what was asked, of whom, when, and what was found | A 2025 survey on where customers borrow, and why |
| Known sensitivities | Groups and situations that need care, and past cases of customer harm | How customers flagged as vulnerable have reacted to marketing before |

*Serves:* 1.2 Start from what is known, 1.3 Test the framing, 3.3 Spell out the bet, 3.4 Decide who it is for and who it is not, 3.6 Hunt for gaps.
*Test questions:* What evidence do we hold that customers borrow elsewhere because of low awareness? How many customers fit this definition?

### A3. Initiative memory

What has been tried before, and what it taught.

| Facet | What it holds | Example |
|---|---|---|
| Initiative records | For each past initiative: what it intended, what shipped or was stopped, and why | The 2025 savings offer in the app: shipped, then withdrawn after four months |
| Results against expectation | What was predicted, what happened, and the best explanation for the difference | Predicted a 3% response; achieved 0.8% |
| Late findings | What was discovered late, at what stage, and what it cost | Wording approval requested in week seven; launch slipped a month |
| Reusable rulings | Expert answers that apply beyond one initiative, each with a date and an expiry | "'You may be eligible' is marketing, not a service message" (ruled 2025, review 2027) |
| What every change of a kind needs | For each common kind of change, the list of things it has always turned out to need | Every in-app offer needs: wording approval, a consent check, exclusion of vulnerable customers, a contact-centre briefing, a record of who saw it |

*Serves:* 1.2 Start from what is known, 2.2 Rough-check each concept, 3.2 Learn from past changes, 4.4 Add organisational requirements, 4.8 Check completeness, 8.6 Leave the next initiative better off.
*Test questions:* What did the last three changes like this one need that their teams didn't expect? Has anyone ruled on this wording before?

### A4. The enterprise map

What exists, who owns it, and how the parts connect.

| Facet | What it holds | Example |
|---|---|---|
| Catalogue | Every platform, shared capability, operational process, data set and channel, each with an owner and a link to its entry at level B or C | The home-screen content platform; contact-centre change readiness |
| Capability vocabulary | A shared, neutral name for each thing the organisation can do, and who provides it | "Select an audience by rule" is provided by the decisioning platform |
| Connections | What relies on what; where data flows | The home-screen platform receives its audience lists from the decisioning platform overnight |
| Touch traces | For past features, which platforms and processes they turned out to touch | The savings offer touched six platforms and three processes |
| Mandates and overlaps | Where one platform is the required choice; where two overlap and how to choose | Decisions about customers go through the decisioning platform, not the marketing platform |

*Serves:* 2.2 Rough-check each concept, 5.1 Translate requirements into capabilities, 5.2 Find candidate providers, 5.4 Find affected operational processes, 5.8 Assign owners and log gaps.
*Test questions:* Which platforms can select an audience, and which one must we use? Which platforms and processes did the last in-app offer touch?

### A5. Rules and reviews

What the organisation and its regulators require, and the reviews that enforce it.

| Facet | What it holds | Example |
|---|---|---|
| Obligations | Each rule as a short entry: what it requires, the source text, and who interprets it | Marketing must be clear, fair and not misleading; interpreted by the marketing compliance team |
| When each applies | The conditions that bring a rule into play, written so they can be checked | Applies to any message that promotes a financial product |
| Review catalogue | Each review or sign-off: when it is needed, the evidence it wants, who decides, and how long it usually takes | Wording approval: needed for any promotion; wants final wording and audience; ten working days |
| Regulated terms | Words with a defined meaning that change what rules apply | "Pre-approved" implies a credit decision has been made |

*Serves:* 3.7 Profile the change, 4.4 Add organisational requirements, 5.6 Find triggered approvals and reviews.
*Test questions:* Which rules apply to a message promoting a loan to existing customers? Does this change need a privacy assessment, and by which condition?

### A6. Decision heuristics and patterns

How this organisation reasons about change. Much of this lives only in experienced people's heads today.

| Facet | What it holds | Example |
|---|---|---|
| The profile questions | The fixed list of questions asked of every change, and what each "yes" brings into play | "Does it decide anything about a customer?" brings in fairness rules and the decisioning platform |
| Impact patterns | Which kinds of change implicate which operational processes and reviews | Any new message to customers means a contact-centre briefing |
| Risk tiers | What makes a change small and reversible, and what makes it high-stakes | Changes that alter what a customer pays are always high-stakes |
| Decision rights | Who decides what, and who can waive a requirement | Only the marketing compliance lead can waive wording approval |
| Reuse or build | The principles for choosing between an existing platform and something new | Reuse unless the platform's owner confirms it can't meet the need within the time frame |

*Serves:* 3.7 Profile the change, 3.8 Set scope and trade-offs, 4.7 Surface conflicts and scope costs, 5.4 Find affected operational processes, 5.9 Assemble the map and prepare questions, 7.5 Choose the path.
*Test questions:* Given this profile, which operational processes are implicated? Who can decide whether fixed rules are enough for choosing the audience?

### A7. Craft standards

How good product work is done here. This is what makes the advisor a capable partner and not just a search tool.

| Facet | What it holds | Example |
|---|---|---|
| Forms | What a statement of intent and a requirement must contain | A requirement has one statement, a test, a source and someone who can confirm it |
| Probe sets | The questions used to find gaps in an idea, and the checklist for pinning a requirement down | "What happens to a customer who becomes ineligible partway through?" |
| Definition of ready | The checks a set of requirements must pass before others rely on it | Every profile line ends in requirements or a reason |
| Examples of good | Strong past intents and requirements, tied to how they turned out | The intent for a change that shipped on time with no late findings |

*Serves:* 3.6 Hunt for gaps, 3.9 Write and test the statement of intent, 4.2 Pin each requirement down, 4.6 Make requirements testable, 4.8 Check completeness.
*Test questions:* Is this requirement specific enough for an owner to answer? What is missing from this statement of intent?

---

## B. Context for each platform or shared capability

Five categories, the same for every platform. The capability owner's agent holds all five in depth. The advisor reads B1 and a summary of B2.

### B1. Identity, ownership and authority

What the platform is, who answers for it, and what the owner's agent may do alone.

| Facet | What it holds | Example: home-screen content platform |
|---|---|---|
| Purpose | What it is for, in two or three sentences | Places messages, offers and prompts in fixed positions on the app's home screen |
| What it is not for | Uses people commonly assume it supports and it doesn't | Not for anything a customer must see by law; those go through the notices platform |
| Capabilities, in shared terms | What it provides, using the names from the capability vocabulary (A4) | "Place content on the home screen"; "hide content after dismissal" |
| Standing | Whether it is the required choice, supported, or being retired | Required for all home-screen content |
| Owner | Who answers for it, how to reach them, and who stands in | The app platform lead; requests go through the platform's queue |
| The agent's authority | What the owner's agent may confirm or commit to alone, and what goes to the owner in person | May confirm what is supported today; may not commit to a date for new work |
| Neighbours | Platforms that overlap or are often confused with it, and how to choose | In-app messages (inbox) are a separate platform; use them for anything the customer may need to find again |

*Serves:* 2.2 Rough-check each concept, 5.2 Find candidate providers, 5.8 Assign owners and log gaps.
*Test questions:* Is this the right platform for a loan offer on the home screen? Who can commit to a change, and can the owner's agent?

### B2. What it can do, and where it stops

The supported features and the edges, written at the same level of detail as a requirement. This is the category most likely to be thin today and the one the validation conversations depend on most.

| Facet | What it holds | Example: home-screen content platform |
|---|---|---|
| Supported features | What it does today, feature by feature | Three content positions; image, heading, 80 characters of text, one button |
| Configurable or needs a change | What a user of the platform can set up themselves, and what needs the platform team | A new offer in an existing layout is self-service; a new layout needs the platform team |
| Hard limits | Volumes, speed, how fresh its data is, which channels and customer groups it covers | Audiences are refreshed overnight; no more than two offers per customer at once; phone app only, not web |
| Known edges | Cases it handles badly or not at all | Joint accounts: content is chosen for the person signed in, with no view of the other holder |
| Surprises | Behaviour that regularly catches people out | A dismissed item comes back after an app update unless a setting is switched on |
| Quality of service | How reliable and how fast it is, and what happens when it fails | If the platform is unavailable, the home screen shows no offers at all |
| Data it holds and shares | What it records and what others can get from it | Records views and taps per customer; available to other teams the next day |

*Serves:* 4.2 Pin each requirement down (after the first loop), 5.3 Check published platform limits, 6.1 Put each requirement to the capability owner.
*Test questions:* Can it hide an offer the day after a customer misses a payment? Can a contact-centre agent see whether a caller was shown the offer?

### B3. What it asks of those who use it

The conditions of use: what the platform requires of a team, and what using it does and doesn't take care of.

| Facet | What it holds | Example: home-screen content platform |
|---|---|---|
| Standards imposed | Rules every user of the platform must follow | Content must follow the design system and pass an accessibility check before it is scheduled |
| What it needs from you | The inputs and their format | An audience list from the decisioning platform; final wording; start and end dates |
| What it takes care of | Obligations that using the platform already meets | Layouts are already approved for accessibility; views are already recorded for audit |
| What stays with you | Obligations the user still carries | Wording approval; the marketing consent check on the audience |
| Reviews it triggers | Reviews that using it, or changing it, brings into play | A new layout triggers a design review and a security review |
| Cost | Whether use is charged, and how | No charge for existing layouts |

*Serves:* 4.4 Add organisational requirements, 5.3 Check published platform limits, 5.6 Find triggered approvals and reviews, 6.1 Put each requirement to the capability owner.
*Test questions:* If we use an existing layout, which obligations are already met and which remain ours? What must we supply, and in what form?

### B4. Getting onto it, and getting it changed

How the platform is engaged, how long things take, and what is already planned.

| Facet | What it holds | Example: home-screen content platform |
|---|---|---|
| Getting started | The steps for a team that is new to it | Request access, complete a one-hour course, get a first item reviewed |
| Asking for a change | Where a request goes, what a good request contains, and who approves it | Requests need the customer need, the volume and a date; approved fortnightly by the platform lead |
| How long things take | Measured times for common requests, not estimates | New offer in an existing layout: three working days. New layout: six to ten weeks |
| Calendar | Release dates, freezes and planning cycles | Ships every two weeks; frozen 15 December to 5 January; plans quarterly |
| How priorities are set | What moves a request up or down the list | Regulatory work first; then by number of customers affected |
| What is planned | Changes on the way, and features being retired | Same-day audience refresh is planned for the second quarter |
| Making the change yourself | Whether a team may contribute a change, and how | Teams may build a new layout themselves; the platform team reviews it |

*Serves:* 5.7 Find capacity, funding and calendar constraints, 6.1 Put each requirement to the capability owner, 7.5 Choose the path.
*Test questions:* If we need a new layout, when is the earliest it could be live? Is same-day refresh coming, and when?

### B5. Experience and judgment

What using the platform has taught, and how its owner thinks. This is the context that turns a description into expertise.

| Facet | What it holds | Example: home-screen content platform |
|---|---|---|
| Past uses | Who has used it, for what, and how it went | Fourteen offers in two years; the three best performers and what they had in common |
| Questions already answered | Questions teams have asked, with the answers | "Can we target by account balance?" Yes, through the audience list, not in the platform |
| Reasons behind the design | Why it works the way it does | The two-offer limit was set after tests showed that more reduced taps on all of them |
| Incidents and lessons | What has gone wrong and what changed afterwards | An offer shown to customers who had closed the product; audience lists are now checked on the day |
| Good patterns | Proven ways of using it well | Offers with one clear action outperform those with two |
| The owner's questions | What the owner asks of any incoming requirement | How big is the audience? How often does it change? What should a customer who dismisses it see next? Who approves the wording? |
| The owner's rules of thumb | How the owner decides when to say yes or no, and what the agent must refer to the owner in person | Anything that needs data fresher than a day goes to the owner in person |

*Serves:* 3.2 Learn from past changes, 6.1 Put each requirement to the capability owner, 6.5 Record the answers and update the map, 8.6 Leave the next initiative better off.
*Test questions:* Given this requirement, what are the first three questions the owner's agent should ask? What went wrong the last time an offer was placed here?

---

## C. Context for each operational process

Five categories, parallel to the platform's but different in substance. A platform is asked "can you do this?" A process is asked "what does this change do to you, and what will it take for you to be ready?"

### C1. Identity, ownership and authority

| Facet | What it holds | Example: contact-centre change readiness |
|---|---|---|
| Purpose | What the process achieves and for whom | Makes sure customer service staff can handle questions about a change from the day it goes live |
| Who does the work | The teams, sites and outside partners involved, and their size | 1,800 staff across three sites, one run by an outside partner |
| What it is held to | The measures the process is judged by | Calls resolved first time; time to handle a call; complaints about service |
| Owner | Who answers for it, how to reach them | Head of customer service operations |
| The agent's authority | What the owner's agent may confirm alone | May say what readiness requires; may not commit training time |
| Related processes | Processes it hands to or is confused with | Complaints handling is separate and has its own readiness needs |

*Serves:* 2.2 Rough-check each concept, 5.4 Find affected operational processes, 5.8 Assign owners and log gaps.
*Test questions:* Who must agree that the contact centre is ready? Which sites and partners does a change to the app affect?

### C2. What triggers it

Which changes affect this process, and how it should find out. Without this, the process is found late or not at all.

| Facet | What it holds | Example: contact-centre change readiness |
|---|---|---|
| Kinds of change that affect it | The types of change that require the process to act | Anything customers can see; any change to fees, eligibility or wording; any new reason a customer might call |
| What is too small to matter | The threshold below which nothing is needed | Changes to colour or layout with no new wording or steps |
| How it wants to be told | Where notice goes and what it must contain | Through the change calendar, with a description of what customers will see |
| How early | The notice it needs for each kind of change | Briefing only: ten working days. New training: six weeks |
| Signs it was missed | How the process finds out when nobody told it | A jump in calls on a topic staff have no guidance for |

*Serves:* 3.7 Profile the change, 5.4 Find affected operational processes, 5.7 Find capacity, funding and calendar constraints.
*Test questions:* Does a new offer on the home screen require the contact centre to act? How much notice does it need?

### C3. What readiness takes

For each kind of change, what the process has to do before launch, and how long that takes. This is the heart of the conversation with a process owner.

| Facet | What it holds | Example: contact-centre change readiness |
|---|---|---|
| Material to update | The scripts, guidance articles, letters and procedures that may need changing | Guidance article on loans; script for "I saw an offer in my app" |
| People to prepare | Who must be briefed or trained, in what way, and how many | All staff get a briefing note; the 200 lending specialists get a 30-minute session |
| What staff must be able to see | The information and screens staff need during a call | Whether this customer was shown the offer, and when |
| Effect on workload | How to estimate extra calls and longer calls | Past offers produced about 15 extra calls per 1,000 customers shown, in the first two weeks |
| Time needed for each step | Measured times for each piece of preparation | Guidance article: five days. Specialist training: three weeks to schedule |
| Calendar | Training cycles, peak periods and freezes | No new training in January, the busiest month |
| Who confirms readiness | Who signs off, and on what evidence | The operations readiness lead, once guidance is live and training attendance passes 90% |

*Serves:* 4.5 Add operational and measurement needs, 5.4 Find affected operational processes, 5.7 Find capacity, funding and calendar constraints, 6.2 Establish what readiness takes with each process owner, 7.5 Choose the path.
*Test questions:* For an offer shown to 400,000 customers, how many extra calls should we plan for? What is the latest date wording must be final for staff to be ready by 1 March?

### C4. Rules and controls it carries

The obligations the process itself must keep meeting, which a change must not break.

| Facet | What it holds | Example: contact-centre change readiness |
|---|---|---|
| Obligations | Rules that govern how the process works | Staff must not give financial advice; complaints must be logged the same day |
| Controls and evidence | Checks the process runs and the records it keeps | Call recording; monthly quality sampling |
| What a change must not break | Conditions any change has to respect | Staff must never tell a customer they "will be approved" |
| Partner terms | What contracts with outside partners allow | The partner site needs 30 days' notice of new training |

*Serves:* 4.4 Add organisational requirements, 5.6 Find triggered approvals and reviews, 6.2 Establish what readiness takes with each process owner.
*Test questions:* What may staff say to a customer who asks whether they will be approved? Does the partner site's contract allow training at this notice?

### C5. Experience and judgment

| Facet | What it holds | Example: contact-centre change readiness |
|---|---|---|
| Past changes absorbed | Changes the process has handled, and how each went | The savings offer: calls doubled in week one because staff hadn't been told the end date |
| What customers ask | The questions and complaints similar changes produced | "Why was I offered this and then declined?" was the top complaint |
| Questions already answered | What teams have asked the process before, with answers | "Can briefing be done by note alone?" Yes, if nothing changes in what staff must do |
| The owner's questions | What the owner asks of any incoming change | What will customers see? Who is excluded, and will they call to ask why? What should staff say to someone who is declined? When does it end? |
| The owner's rules of thumb | How the owner judges the size of the impact | Anything that can end in a customer being refused needs specialist training, not just a note |

*Serves:* 3.5 Walk the experience, 3.6 Hunt for gaps, 6.2 Establish what readiness takes with each process owner, 6.5 Record the answers and update the map.
*Test questions:* What will customers call about? Given this change, does a briefing note suffice or is training needed?

---

## D. Context about the context

Levels A to C say what should exist. Level D says how it is labelled, what "good" means, how it is tested, and who keeps it alive.

### D1. A label on every item

Each item of context, down to a single line, carries the same short label, so a person or an agent knows how far to trust it.

| Facet | What it records | Example |
|---|---|---|
| Source | Where the item came from | The platform's release note of March 2026 |
| How it was written | By its owner, by another person, by an agent from documents, or by an agent from a conversation | Drafted by an agent from three past requests |
| Confirmed or not | Whether the owner has confirmed it, and when | Confirmed by the platform lead, 4 November |
| Expiry | The date after which it is treated as unconfirmed | Expires after 12 months, or at the next release |
| Disputed | Whether another source disagrees | The guide says overnight; a recent answer says same-day |

### D2. The standard for an entry

What a platform or process entry must contain to count as usable.

| Facet | What it settles |
|---|---|
| Required categories and facets | Which of the facets above are mandatory, which are optional, and which may be marked "none" or "not known" |
| Level of prescription | Where a fixed form is required (limits, times, calendars), and where free text is better (reasons, lessons, rules of thumb) |
| Shared vocabulary | Which terms must be used the same way everywhere, such as capability names and kinds of change |
| Level of detail | How specific an item must be: the same level as a requirement, so the two can be compared |

### D3. Tests for the context

Four kinds of test, each answering a different question.

| Test | The question it answers | How it works |
|---|---|---|
| Coverage | Is anything missing? | Every required facet has content, or an explicit "none" or "not known" |
| Known-answer questions | Does the entry give right answers? | A set of questions with answers the owner has agreed, put to the owner's agent regularly |
| Replay of past initiatives | Would this context have prevented a real surprise? | Take a past initiative and its late findings; check whether the context, as it stands, would have surfaced them at the start |
| Signals from use | Is it holding up in practice? | Count the questions the owner's agent couldn't answer, the answers an owner later corrected, and the surprises found after validation |

### D4. Levels of readiness

Not every entry needs to be complete. What it needs depends on which jobs rely on it.

| Level | What exists | Jobs it can support |
|---|---|---|
| 1. Listed | B1 or C1 only: what it is and who owns it | Rough checks of a concept (2.2); finding candidates (5.2) |
| 2. Described | Adds B2 and B3, or C2 and C4 | Checking requirements against the written record (5.3 to 5.6) |
| 3. Conversational | Adds B4 and B5, or C3 and C5, including the owner's questions; passes known-answer tests | Conversations with the owner's agent (tasks 6 and 7) |
| 4. Trusted to commit | Passes replay tests; the owner has set what their agent may agree alone | Commitments made agent to agent (8.2) |

### D5. Keeping it alive

| Facet | What it settles |
|---|---|
| Who writes | The owner, the owner's agent drafting for them, or agents working from existing documents and past requests |
| Who confirms | The named person whose confirmation turns a draft into something others can rely on |
| What triggers an update | A release, a changed process, an expired item, a corrected answer, a question that couldn't be answered |
| Learning from use | How answers given in validation conversations flow back into the entry |
| Retiring | Who removes or marks items that are no longer true |

---

## What we are deliberately leaving out

- Technical documentation for engineers: code, interface specifications, architecture diagrams. The entries link to it and don't repeat it.
- The full text of policies and regulations. A5 holds short entries that point to the source.
- A map of which individual knows what. Ownership is recorded by role.
- Anything no job asks for.

## Where the taxonomy is least certain

1. **B2 and C3 are the expensive ones.** Limits, edges and readiness needs are where most of the writing effort would go and where the tests matter most.
2. **A6 and the owners' rules of thumb may resist being written down.** They are judgment, and a rigid form could flatten them.
3. **Whether B5 and C5 are written at all, or only accumulate.** They may be better built up from real conversations than drafted in advance.
4. **Whether five categories hold for every platform and process.** A data platform, an outside supplier's service and a branch process may each need a variation.
