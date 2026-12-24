---
name: pr-description
description: Write or rewrite a pull request description that a teammate understands in about a minute, with before/after screenshots, the fix in a few short bullets and a simple diagram, then publish it on GitHub. Use when opening a PR, when asked to write, shorten, clean up or make a PR description human-readable, or when new commits made an existing description outdated. Not for reviewing code or writing commit messages.
---

# PR description

Long descriptions don't get read. Show the change, say what it does for people, and stop. A teammate who has never seen the task should understand it in about a minute.

## What goes in

Use this order. **Leave out any section that doesn't apply**; a small PR may need only the first three.

1. **Ticket link**, on one line: `Fixes [ABC-123](url).` Skip it if there is no ticket; never invent one.
2. **Before and after**: a two-column table of screenshots, then one sentence saying what they show (which screen, seen by whom). If nothing visual changed, write one or two sentences of real proof instead, or a tiny before/after table, such as an error that no longer happens.
3. **The fix**: up to three short bullets about what people can do now. For internal work, say what is now true.
4. **The whole flow**: a small Mermaid diagram, only when several steps or services are involved. Use plain words ("the app asks for the teams"), not function names.
5. **Backend**: one or two sentences, if it changed.
6. **Frontend**: one or two sentences about what happens on screen, if it changed.
7. **The long-term fix**: two broad sentences, only if this PR is a workaround.
8. **Folded extras**: a script a reviewer could reuse, inside `<details>`, with how to run it.

If merging needs something from a person (a migration, a setting, a deploy order, a breaking change), add one bold line right after the ticket link. This is never optional.

## What stays out

- A recap of the problem. The ticket and the "before" screenshot already tell it. With neither, give it one sentence.
- "How I tested it", when the screenshots or proof line already show it.
- File, component, hook and function names.
- Lists of commits, passing checks or review rounds.
- Small side changes. Tell the user about them in chat instead.

## Steps

1. **Read the real change.** Look at the full diff against the PR's base branch, the ticket, the current description if there is one, and the repo's PR template and recent PR titles. Describe what the code does now, not what was planned.
2. **Get the proof.** Reuse screenshots from the work if they still match the code. Otherwise take them: same screen, same data, same size, cropped to what changed. "Before" comes from the base branch, in a separate worktree so the user's files stay untouched. If you can't run it, use a proof line you can back up. If you have no proof, tell the user; never make one up.
3. **Check the images for private data.** Use test data, and crop out customer names, emails and tokens. In a public repo, anyone can see them.
4. **Host the images outside the PR diff.** Follow the repo's own way if it has one. Otherwise run this script from the repo; it pushes the images to a `pr-assets/<id>` branch without touching the current branch, and prints the URLs. `<id>` is the ticket or PR number.

   ```sh
   bash <this-skill>/scripts/host-images.sh <id> before.png after.png
   ```

   That branch must stay after the merge, or the images break.
5. **Write it**, using the template below. Short sentences, everyday words.
6. **Cut it, then check it.** Remove every sentence a reviewer wouldn't miss. Then check each claim left against the diff.
7. **Publish it directly**, without asking for approval first. Write the body to a file and use `gh pr edit <n> --body-file <file>`, or `gh pr create` when the user asked to open the PR. Keep required template sections and anything a teammate or a bot added.
8. **Look at the result.** Open the PR and check that the images load and the diagram renders. If you can't open it, say you didn't check.
9. **Reply in chat** with the link, then what you left out that a reviewer may ask about (a risk, something untested, a side change), each with a one-line answer ready to paste. If something left out could change whether the PR is safe to merge, put it in the description instead.

When later commits change the behaviour, update the description and the screenshots too.

**Title:** follow the repo's style. By default, `fix(area): plain outcome (ABC-123)`, such as `fix(tickets): let agents pick a team (ABC-123)`.

## Template

````markdown
Fixes [ABC-123](https://example.com/ABC-123).

| Before | After |
| --- | --- |
| <img width="320" alt="The Team field is empty" src="BEFORE_URL"> | <img width="320" alt="The Team field shows Billing" src="AFTER_URL"> |

Both show the same ticket, seen by an agent who isn't in any team.

## The fix

- Agents can now see every team and move a ticket to another one.
- The ticket always shows its team's name.

## The whole flow

```mermaid
sequenceDiagram
    actor Agent
    participant App
    participant Server
    Agent->>App: Opens a ticket
    App->>Server: Which teams are there?
    Server-->>App: Every team, names only
    Agent->>App: Picks another team
    App->>Server: Move the ticket
    alt Allowed
        Server-->>App: Done
    else Not allowed
        Server-->>App: Refused, nothing changes
    end
```

## Backend

Anyone who can edit tickets can now list the teams. They only get basic details, not the members.

## Frontend

The ticket shows its team's name, and the dropdown lists every team.

## The right long-term fix

This rule belongs in the shared permissions service. Once it is there, this check can go away.

<details>
<summary>The script that simulates an agent (not part of this PR)</summary>

One sentence on what it does, the script, and the command to run it.

</details>
````
