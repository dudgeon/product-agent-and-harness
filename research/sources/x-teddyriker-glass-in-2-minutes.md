---
title: "Biggest themes we hear from customers on Glass ... How this works in Glass, in 2 minutes"
source_url: https://x.com/teddy_riker/status/2125251023820448168
author: Teddy Riker (@teddy_riker), Product Management, Ramp
publisher: X
published: 2026-11-24
retrieved: 2026-11-24
type: video
evidence: vendor-claim
filed_by: competitive-teardown-ramp-glass
themes: [scoped-governance-containers, org-context-grounding, remote-agent-invocation, cost-control-routing, shared-persistent-sessions, org-learning-loop, skills-marketplace]
relevance: high
---

## Relevance to the project

The first screen-level walkthrough of Glass as sold to outside companies, six weeks after the October launch: it shows that the product is now organised around **spaces** (private, shared, company), each a bundle of files, connections, automations and chats, with a written guide applied to every chat and permissions per space. That is a concrete, shipped answer to how a persistent, shareable agent workspace scopes context and governance: by container, not by user or by org. It bears on the register's context-and-memory, session-persistence-sharing, governance-control-plane and remote-invocation questions, and on how intent-shaping work could live in a team space with its own guide, pinned playbooks and scheduled jobs. Everything here is Ramp's own demo (vendor claim), using demo data in places.

## Themes

- **scoped-governance-containers**: "Everything in Glass revolves around the concept of a space" (00:11). A space has a guide ("Give Glass context and instructions for every chat in this space", 00:36 frame), pinned knowledge that "only space owners and managers can change" (00:57 frame), member roles "Full access" / "Can use", and an access setting such as "Everyone at Ramp" (00:51 frame).
- **org-context-grounding**: the company space is "the new hire starter kit ... company goals, team structure, what tools you use, and key data definitions" (01:07–01:24). In admin it is one "Company Wiki" file, "In every chat", "Glass reads this whole file in every chat. One file, up to 8,000 characters" (01:18 frame); its text tells the agent to ground company facts "in connected sources or explicit user input; do not invent missing details".
- **remote-agent-invocation**: automations are first-class objects with natural-language instructions, a weekly or interval schedule with time zone, "Same chat" output, Run now / Pause / Resume and a run history (00:39 frame); a shared space lists jobs like "Follow up when Glass PR #4161 merges — every 15 minutes" and "Thursday async standup" (01:00 frame). "Automations that can run in the background ... keep working even while you're away" (00:25).
- **cost-control-routing**: "access to all the latest models with requests routed to the best one, balancing cost, speed, and output" (01:24); the composer's model picker defaults to "Auto"; a graphic maps prompt types (classify, long context, high accuracy, complex reasoning, SQL, coding) to models from OpenAI, Anthropic, xAI and Moonshot (01:30 frame).
- **shared-persistent-sessions**: "Shared spaces are how individuals collaborate with their teams ... any member of that space can pull from its knowledge" (00:48); joining a space shows "all chats and files in this space, including everything already here" (00:51 frame).
- **org-learning-loop**: Ramp uses shared spaces for "tracking team and project updates, and sharing best practices for building artifacts like pitch decks, prototypes, and budgets" (00:57).
- **skills-marketplace**: a skill appears as a pinned markdown file in a space ("Daily Standup Topics Skill": purpose, the Linear document it edits, usage steps naming "the Linear plugin (plugin-linear)") (00:57 frame); admin has a "Plugins" section (01:18 frame).

## Key points

- **Post text:** three "biggest themes we hear from customers": every employee should have their own private EA; AI use should start from a shared company foundation; team processes need to outlast individuals. These are Riker's summary of customer conversations, not data.
- **Problem statement (00:00):** "Today, AI is extremely single player ... sharing [skills and processes] with teammates is painful. We built Glass to solve that problem."
- **Space anatomy (00:11–00:28):** files, connections to external systems (email, calendar, document management), and background automations. Tabs on a space: Overview, Files (or Resources), Automations, Chats, Apps; header chips show the guide and linked Slack channels (one space links "4 Slack channels").
- **Three tiers (00:33–01:24):** private space ("your executive assistant": personal tools, daily briefs, scheduled tasks, "private to only you"); shared spaces (multi-member; Ramp's own include a 66–67-member "Team Glass" product space, a marketing intake space and a customer-feedback space); one company space per organisation that everyone is in by default.
- **Connectors shown (00:18):** Air, Airtable, Asana, Figma, GitHub, Google Calendar/Docs/Drive/Slides, Linear, Notion, Slack. The company wiki's tool inventory lists Notion, Salesforce, Zoom (one needing reconnection) and says it is "not a live connection-status report".
- **Automation guardrails written as prose (00:39 frame):** an internal automation's instructions limit it to source collection and a review queue, "No publishing, no external messages, no editing published content", and tell it not to rebuild an existing pipeline. The video does not show whether such limits are enforced by permissions or only by instruction.
- **Company wiki as safety framing (01:18–01:21 frames):** besides company facts, it carries operating rules: treat payments, transfers, card changes and accounting entries "as real, with normal authorization, review and safety requirements".
- **Client:** a macOS desktop app (sidebar: New chat, Home, Spaces, Folders, Recents; workspace switcher); admin area: Browser, Plugins, Company Wiki, Users, Usage & billing. Dates on screen (guide "Updated Nov 12", a run on Oct 29) place the recording in November 2026.
- **Close (01:32):** "Glass is a platform where your whole team can work with AI together, sharing knowledge and context across the company. Get started today at ramp.com/glass."

## Notable quotes

- "Today, AI is extremely single player." (00:00)
- "Everything in Glass revolves around the concept of a space." (00:11)
- "You can think of this as the new hire starter kit. Everyone is in it by default." (01:11)
- On screen: "Glass reads this whole file in every chat. One file, up to 8,000 characters." (01:18)

## Frames

Key frames with captions: [08-glass-video-frames.md](../../tasks/competitive-teardown-ramp-glass/08-glass-video-frames.md#riker-walkthrough) (Ramp's images, a few employee details redacted).

## Full text

_Full text omitted from the public repository; see `source_url` for the original._

## Could not verify

- Riker's title beyond the video's lower third ("Product Management, Ramp").
- Whether the space, automation and wiki features are generally available or early-access only; whether automation limits are enforced or advisory; whether the routing graphic reflects the live model list.
- How the April "memory files from an offline pipeline" design relates to spaces and the 8,000-character wiki (replaced, layered, or both); the video does not say.
