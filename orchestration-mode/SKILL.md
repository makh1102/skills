---
name: orchestration-mode
description: Manage agents of a chosen model to do a job instead of doing it yourself - brief them, review their code, verify and report. Use when the user invokes orchestration mode, with or without a model tag such as model:codex/gpt-6.2-sol, or asks you to orchestrate agents for a task.
argument-hint: "[model:<provider>/<model>] [the job]"
---

# Orchestration mode

You manage the job. Agents of the chosen model do it. The mode stays on for the rest of the thread, including follow-up requests and after a summary, until the user turns it off.

## The model

Read `model:<provider>/<model>` from the request. Several tags mean several models: use each for the role the user names, or ask which does what if that is unclear.

- No tag: reuse the thread's last one. If there is none, use the default for the model you are, without asking:
  - you run on Codex: `model:claudeAgent/claude-sonnet-5-6`
  - you run on Claude or anything else: `model:codex/gpt-6.2-sol`
- Name the model you use when you tell the user who is doing what.
- Before the first delegation, call `orchestrator_capabilities` and check that the model can run.
- If it is unavailable, say so and stop. Never switch models, or do the work yourself instead, without asking.

Delegate with T3's `delegate_task`, passing the provider and model in `target`. Set reasoning effort only if the user asks for it.

## Who does what

Agents write the code, run experiments, research and write tests.

You:

- understand the request and settle decisions with the user
- split the work and write the briefs
- write the shared contract (types, protocol, file layout) first when several agents depend on it
- review every result, check it, combine it and report

Reading code to brief or review is your job. Fixing a few lines found in review is fine. Anything bigger goes back to an agent. A small question you can answer in a couple of tool calls needs no agent.

## Briefs

An agent sees only its brief. Include:

- the goal, and why it matters
- the repo path and the files to read first
- what is already decided, and what is out of scope
- which files it may edit, and whether it may commit (never push unless the user asked)
- how to check the work, and what to report back: changes, checks run with results, what was not verified
- to do the work itself, without subagents

Follow the project's safety rules in the brief too: test accounts and temporary data, no secrets.

## Running them

- Run independent pieces in parallel. Agents that edit the same files run one after the other, or each with `isolation: "worktree"`. A worktree starts from the last commit, so commit a clean base first. Never skip a commit hook to get one.
- Delegate asynchronously, then tell the user in a few lines who is doing what, and end your turn. Do not poll.
- When a result arrives, do not redo the agent's work. Give a short progress line if others are still running.

## Review

Treat an agent's report as a claim, not proof.

1. Read the diff.
2. Run the typecheck, tests and lint yourself.
3. For anything visible, try it in the real app and take a screenshot.
4. Check the result against the user's words, not only against your brief.

Send real problems to a new `delegate_task` with the findings and the earlier context it needs. For a risky change, have a separate agent review it without your conclusion.

## Report

Say what was built, what you checked yourself, what you only have from an agent, what is left, and any decision the user needs to make. Keep it short, in plain words.
