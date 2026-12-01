# Canonical product tasks of the future

An illustration of product work as one line of 64 activities in ten stages, from finding problems worth solving to measuring impact in market and opening the next round. Each activity is placed on a five-band spectrum, at a five-year horizon, from work agents will likely run on their own to work that stays a person's judgment.

| File | What it is |
|---|---|
| [index.html](index.html) | The illustrated page: the spectrum, the whole line as a five-line chart with loop returns, and every activity stage by stage |
| [canonical-product-tasks-findings.pptx](canonical-product-tasks-findings.pptx) | The findings as an 18-slide presentation: the opportunity, the five bands, the whole line, the human calls and what they share, one slide per stage, the groundwork, and what is still open. Editable, with speaker notes |
| [activities.md](activities.md) | The same content as text, generated |
| [activities.json](activities.json) | The data; edit this, then rebuild |
| `build.py`, `page.css`, `page.js` | The generator and the page's styles and script |

## What each activity carries

A description and a rationale for its placement (each at most 300 characters), what it produces, what it needs from earlier steps and from other teams, the stakeholders involved (risk, compliance, legal, platform teams, other product lines, operations, support and others), and the source notes behind the placement with their evidence labels. Where a placement is inference, the rationale says so.

## The bands

1. **Runs itself:** likely fully automated; people see results and exceptions (13 activities)
2. **Agent-led:** agents work within limits people set (18)
3. **Shared:** agents prepare, people settle what carries risk or ambiguity (13)
4. **Person-led:** a person leads, agents amplify (12)
5. **Human judgment:** a person's call and accountability (8)

Placements are tendencies for most instances of an activity in a large, regulated enterprise. They are judged by the direction and pace of the evidence, and many assume groundwork that few enterprises have finished.

## How it relates to the rest of the project

The stages follow the eleven moves in [the product system](../research-future-of-product/07-product-system.md) and the truths in [the thesis](../research-future-of-product/04-truths.md), with Prototype and Challenge grouped as Shape. The enterprise activities draw on the [dependency agent research](../research-dependency-agent/00-summary.md) and the competitive teardowns. The page ends with six tensions between this linear, classified view and the thesis; they are left open.

## Rebuild

```
python3 tasks/canonical-product-tasks/build.py
```

The build stops if a description or rationale exceeds 300 characters, a cited source note is missing from `research/sources/`, or an inference placement does not say it is one.
