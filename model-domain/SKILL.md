---
name: model-domain
description: Explain what the things in a system are and how they relate, then build a database model of them together with the user. Uses one everyday example, one-to-many and many-to-many relations, and checks against real data. Use when the user asks what a concept, entity or table is, how concepts relate, or to model a domain or database. For how a feature works step by step, use investigate.
---

# Model a domain

Help the user understand the concepts well enough to design with them. Build the model over several short turns: answer the question asked, then let the user steer. Stay read-only unless asked to change something.

## Ground it first

Read the schema, types and code that writes each concept, and count real records when data is available locally or was supplied. Follow the project's rules on production data and private content. Never present a guess about a relation as a fact: say whether it comes from the code, the data or your own proposal.

## Explain the concepts

- Start with the few concepts that matter for the question, one plain sentence each, with counts when known. Name what you left out.
- Pick one everyday object, such as a coffee machine, and map every concept onto it. Keep that same object for the whole conversation. Say it is made up, and add a real record when it helps.
- Separate concepts that are easy to confuse with a small table and a quick test, such as a fact (a value) against a trait (a sentence). Check the test against how the code really sorts them.
- Say who makes each thing: a person, code or an LLM, and what checks it.
- Give each concept one name and keep it. When the code uses the same word for something else, such as "entity", say which one you mean.

## Draw the model

- One box per concept, with its few meaningful fields. Leave out IDs, keys and timestamps.
- Label both ends of every line "one" or "many", and show one-to-many and many-to-many differently. Mention when an end can be empty.
- Draw many-to-many as a plain line, without a middle table. When the relation holds information of its own, such as a type, dates or a quote, say so and propose a table for it.
- Label a relation from a concept to itself clearly, since a loop is easy to miss. Name its two ends, such as "from" and "to".
- Under the diagram, put each relation in words, using the everyday object.
- Say where the model differs from what the code stores today.

In T3 Code, use html_preview, then html_render. Start from `assets/concept.html` (one concept and its parts) or `assets/model.html` (the full model) and replace their content; they are examples, not the answer. Check for overlapping lines and clipped labels. Elsewhere, use a Mermaid `erDiagram`.

## Test and refine it together

- Test each relation with a question the data can answer: "is this reused?", "can it have none?", "can it have several?". Report the count and one real example, then change the model or say why it stays. Two records that share a name are not a reused record.
- When the user explains it back, say first what is right, then correct only what is off, with a small example.
- When they object to the model, check before agreeing or defending it.
- When you were wrong earlier, say so plainly and correct it.
- Redraw the full model after each accepted change, so the latest one is always complete.

Keep replies short, in everyday words. Dictated messages can contain wrong words: read them by meaning ("codes" for "quotes") and say how you read it when it matters.

## Finish

Once the user is comfortable with it, show the final model and list what differs from today's storage and what is still undecided. Offer the next step, such as a schema or a design. Do not start it unasked.
