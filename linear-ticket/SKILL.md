---
name: linear-ticket
description: Create a small Linear ticket (one sentence, human readable) assigned to the user, then, if the user wants, wait for the BugBuster bot to lint it and fix every problem it reports. Use when the user asks to create, open, file or log a ticket, issue or bug in Linear for a small piece of work. Only creates the ticket; it does not solve the problem.
---

# Linear ticket

Create one small Linear ticket for the user. Stop once the ticket exists and, if the user chose to wait, BugBuster is satisfied.

## Scope

- **Create the ticket only.** Do not investigate, fix, branch, commit or open a PR unless the user asks for that separately.
- **Small tickets only.** One clear change that one person can do in a day or less (estimate of 1–2 points). If the request is bigger, needs several sub-tasks, or needs a spec, say so and ask the user whether to split it. Do not create it as one large ticket.

## Steps

1. **Ask whether to wait for BugBuster.** Before anything else, ask with `AskUserQuestion`: wait for BugBuster and fix what it flags (steps 7–8), or create the ticket and stop. Skip the question only if the user already said which in their request.
2. **Gather the facts.** Work out what is broken or needed, and why, from the conversation, the repo or Slack. Look things up instead of asking. Ask the user only when the core of the ticket is unclear.
3. **Check for duplicates.** Search with `list_issues` using a keyword query. If a matching open issue exists, show it to the user and stop.
4. **Pick the team.** Use the team the user names. Otherwise use the team from the user's recent issues, for example the issue tied to the current branch or a recent commit (`SHK-1234` → look it up with `get_issue`). If it is still unclear, ask.
5. **Write the ticket.**
   - **Title:** short and plain, saying what to do, for example "Fix growth repo CI by replacing Ermek's PAT with the shared Botpress Cloud PAT".
   - **Description:** **one sentence** that a person can read: what is wrong, and what the fix is. Put names of secrets, files or functions in backticks. No headings, no plan, no "Agent notes".
6. **Create it** with `save_issue`, setting everything BugBuster checks up front:
   - `assignee: "me"`
   - `labels`: a type label (`bug`, `feature`, …) **and** one `area.*` label. If unsure which labels exist, call `list_issue_labels` for the team.
   - `priority`: 1 Urgent, 2 High, 3 Medium, 4 Low. Pick from impact. Something that blocks other people, such as broken CI, is High.
   - `estimate`: 1 for most small tickets, 2 at most.
   - `state`: "Todo" unless the user says they are starting now ("In Progress").
7. **Wait for BugBuster** (only if the user chose to wait; otherwise skip to step 9). BugBuster lints new tickets and posts a comment from "Botpress Operations" that starts "BugBuster Bot found the following problems with …". It usually arrives within a minute or two.
   - Read the comments with `list_comments` on the new issue. If there is no BugBuster comment yet, check again a few times before giving up. Do not use a blocking `sleep`. Do other short work between checks, or use the harness's wait or wakeup tool.
   - If nothing shows up after a few minutes, tell the user BugBuster has not reported yet, and that they should fix anything it flags later.
8. **Fix everything BugBuster reports.** Update the issue with `save_issue` (`id` set) for each point, for example a missing `area.*` label, priority or estimate. Then remove the `lintdetected` label it adds (`removeLabels: ["lintdetected"]`). Read the comments again to confirm no new complaints arrived.
9. **Report back** in a few lines: the ticket link and ID, its one-sentence description, the team, labels, priority and estimate, and what BugBuster flagged and how you fixed it. If you did not wait, say so, and that the user should fix anything BugBuster flags later.

## Don'ts

- Don't write long descriptions, checklists or implementation plans into the ticket.
- Don't assign the ticket to anyone else unless the user asks.
- Don't wait for BugBuster when the user chose not to.
- Don't treat BugBuster's comment as done until every point it lists is fixed.
