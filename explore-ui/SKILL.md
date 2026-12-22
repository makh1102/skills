---
name: explore-ui
description: Build interactive UI alternatives for a proposed feature or redesign, compare them in context, and translate the chosen direction into an implementation plan. Use when exploring layouts, interaction patterns, or visual variants before or alongside implementation.
---

# Explore UI

Infer the user task, audience, and design decision from the conversation, screenshots, and relevant code. Inspect the current screen, neighboring patterns, and available data when accessible. Start with reasonable assumptions and flag only those that affect the choice.

## Show the decision

- Default to three labeled alternatives (A/B/C) in one interactive comparison. Adapt to the requested scope. Give each a distinct approach to the actual decision, such as inline editing versus a side panel. For a focused styling question, isolate the requested variable.
- Keep surrounding UI, realistic sample content, and starting state consistent. Use the project's design system. For Botpress, check installed Origami components and examples at ui.botpress.tools as applicable. Identify simulated components or unavailable data.
- Let the user switch variants without losing the scenario. Make the primary action and its outcome usable, including relevant states such as edit, cancel, dismiss, undo, empty results, loading, and failure. Keep simulated actions local and resettable.
- Show the result directly. In T3 Code use html_preview followed by html_render for self-contained prototypes. Elsewhere provide a runnable local artifact. Inspect the rendered layout where possible, check narrow widths and keyboard interaction, and distinguish simulated behavior from verified app behavior.

## Make the choice actionable

Recommend one option in a sentence tied to the user's goal. Explain the main tradeoff and identify the components, data requirements, and behavior that would change. Keep variant labels stable across iterations so feedback like "A with B's actions" can be applied directly. Carry forward settled choices.

Keep exploration separate from application code unless implementation is requested. If asked to choose and implement, proceed with the recommendation in the same turn. If the user reserved the choice, wait for their selection. Implement only the chosen design using real project components and data, run relevant checks, and report what was verified and what remains simulated.
