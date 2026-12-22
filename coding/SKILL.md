---
name: coding
description: Implement features, fix bugs, refactor, and verify changes in an existing codebase. Use when the user wants working code or a concrete fix. For explanation, design exploration, or review alone, stay within that request.
---

# Coding

Take the requested change through implementation and verification. Use the current model by default. Reuse decisions, screenshots, and test scenarios already supplied. Resolve routine choices from repository evidence. Ask only when a missing decision materially changes the product behavior, compatibility, or scope and cannot be inferred.

## Establish the outcome

- Read applicable repository instructions. Check the checkout, branch, and working changes. Preserve unrelated work and the intended base of any stacked changes.
- Identify what the user should be able to do and the observable result that would prove it works. For a bug, reproduce it when feasible or trace the failing path and distinguish evidence from hypotheses.
- Find the closest working example. Trace the affected path far enough to identify where the behavior belongs, including callers, data contracts, persistence, and refresh behavior when relevant.
- For simple changes, proceed directly. For cross-layer or risky work, briefly describe the approach, important tradeoff, and verification before editing. Continue unless a decision genuinely needs the user.

## Implement the agreed behavior

- Deliver the smallest complete change across the affected layers. Reuse existing APIs, components, and patterns. Keep unrelated cleanup and speculative abstractions out of the diff.
- For Botpress UI, follow the selected design and existing Origami components, tokens, and interactions. Check neighboring screens for consistency. Preserve relevant loading, empty, error, and permission states.
- In TypeScript, prefer inference, narrowing, and validation at external boundaries. Avoid type assertions, unchecked casts, and suppressions that hide a contract mismatch.
- Preserve existing callers and stored data unless the requested change requires a migration. Account for mixed versions when changes ship separately.

## Verify like a user

- Add or update focused regression coverage where the project supports it. Run relevant tests, type checks, lint, or builds using project commands. Investigate failures, fix in-scope causes, and rerun affected checks.
- For user-facing behavior, exercise a realistic scenario in an authorized local or test environment when possible. Confirm the right workspace and feature flags. Check the result the user sees and one meaningful failure or boundary case. For persisted changes, reload or read back the result. For asynchronous work, verify completion beyond the initial acknowledgement.
- Use browser evidence when requested or supported by the environment's tool rules. Include a useful screenshot for visual work when available. Identify mocked dependencies and untested paths. Never present a passing unit test as proof of a live integration.
- Review the final diff against the requested outcome. Check for unintended edits, broken callers, missing access checks, and regressions relevant to the change. Fix concrete issues and repeat affected checks.

## Scale review to the task

Handle ordinary changes directly. Use independent agents when requested or required by applicable project instructions. For a requested deep design review, use $software-design-philosophy when available. Prioritize evidence-backed findings by impact. Keep review focused on the affected design. Report unresolved concerns without requiring a perfect score or repeated approvals unless explicitly requested.

## Finish

Lead with the user-visible result. Summarize checks and outcomes, any material assumptions, and remaining gaps. Include reproduction steps or exact commands when useful. Keep implementation local unless the user also requested delivery actions such as committing, pushing, opening a PR, or deploying.
