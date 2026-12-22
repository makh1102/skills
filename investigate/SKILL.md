---
name: investigate
description: Explain how an existing feature works end to end with source-linked visual walkthroughs, sequence diagrams, and data models. Use when tracing a user action or displayed value through UI, APIs, backend services, jobs, and storage.
---

# Investigate a feature

Teach the feature through one representative user story. Infer the starting point from the request, screenshot, route, or current work. If several flows fit, pick the most relevant one and state the scope. Keep the investigation read-only unless changes are requested.

## Follow the evidence

- Find the actual entry point and the observable result. Use code navigation or a symbol graph to find candidates, then verify connections in source. Check route registration, dependency wiring, flags, and workspace or permission checks where they change the path.
- Follow one illustrative record or identifier through UI state, client calls, request handling, business rules, and storage. Track renames, joins, filters, and derived values. For a displayed metric, work backward to the events or writes that supply it and explain the calculation with small numbers.
- Check queries against schema definitions and migrations. Identify the source of truth, which operations read or write it, and what is cached, calculated, or transient. If storage is external or absent, show that boundary.
- Trace the return journey. Explain what refreshes the screen, when changes become durable, and why a user might see stale or missing data. For asynchronous work, connect producers to consumers by event or queue name and distinguish acknowledgement from completion.
- Cross-check significant branches against tests or available runtime evidence. Distinguish code-derived behavior, observed behavior, and inference. Mark unresolved edges and identify the missing evidence. Use synthetic examples and redact sensitive values.

## Show how it works

Start with a plain-language summary of what the user does, what the system decides, and what they see. Then render complementary views with consistent names, step numbers, and example data.

1. **Architecture graph** — show the participating components grouped by responsibility. Label arrows with the action or data exchanged.
2. **Sequence diagram** — show time flowing downward across participant lifelines. Include calls, responses, background work, and the most informative alternate outcome. Mark where the UI changes.
3. **Data model** — where applicable, draw the relevant entities, keys, and relationships. Distinguish enforced constraints from application-level links. Show a small before-and-after example for writes or a worked query result for reads.
4. Add a state diagram, decision tree, or timeline when it explains a tricky rule the other views miss.

In T3 Code, use html_preview then html_render to display a self-contained interactive walkthrough. Prefer inline SVG and HTML with no remote dependencies. Let the reader step through the sequence and inspect each step's inputs, outputs, and source references. Keep diagrams readable at the available width, split dense flows, and check for clipped labels or overlapping arrows. If rendering is unavailable, provide Mermaid diagrams and a numbered walkthrough.

Close with the key takeaway, the most useful places to inspect or change the behavior, and any remaining uncertainty. Link important steps to actual source files and line numbers in the response. Keep deeper implementation detail available without making the reader learn every symbol first.
