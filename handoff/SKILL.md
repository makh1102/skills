---
name: handoff
description: Prepare a concise, paste-ready continuation brief for another thread or agent. Use when the user wants to pass on decisions, relevant files, progress, verification, and remaining work so a new conversation can resume a task.
---

# Handoff

Write one self-contained message addressed to the receiving agent. Default to the current thread and the latest active objective. If the user names a source thread, read it first. Respect any requested focus or audience. Give later corrections precedence over earlier plans.

Check current evidence before summarizing. For coding work, inspect the relevant checkout, branch, HEAD, status and scoped diffs when accessible. Distinguish committed, pushed, and local-only changes. Flag work that another checkout will lack, including untracked artifacts. Avoid attributing unrelated edits to this task. Mark stale or unverified information explicitly.

Use short sections and omit empty ones.

- **Goal** — State the desired outcome, success criteria, and any scope boundaries.
- **Decisions** — Capture confirmed choices and why they matter. Separate suggestions from decisions. Describe chosen designs in words so labels like "B" make sense without the original preview.
- **Current state** — Explain what works, what remains partial, and where to find it. Include relevant workspace, branch, commit, PR or issue links, and a small map of files or symbols with their roles. Use repository-relative paths for portability alongside local links when useful.
- **Verification** — Record checks actually run and their outcomes, important failures, and what remains untested. Mention failed approaches only when they prevent repeat work.
- **Resume here** — Lead with the first concrete action, then list remaining steps in dependency order. Identify any blocker and what would resolve it. If complete, say so without inventing tasks.

Assume the recipient cannot see this conversation. Replace vague references with concrete details, preserve unresolved questions, and remove secrets, private payloads, and irrelevant history. Include only commands safe to repeat in the stated context. Check that the recipient can tell where to start and how to recognize completion.

Return the brief in chat by default. Creating a thread, sending the brief, saving a file, or continuing implementation requires a corresponding user request.
