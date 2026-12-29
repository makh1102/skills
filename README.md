# Skills

Install the main skills globally for Codex with the skills CLI.

```sh
npx skills add makh1102/skills -a codex -g --skill coding explore-ui investigate handoff linear-ticket pr-description challenge-me animate-flow model-domain
```

To install just one, keep only its name after `--skill`.

| Skill | Example prompt |
| --- | --- |
| [investigate](investigate/SKILL.md) | `$investigate` Trace how a customer question reaches the analytics dashboard. |
| [explore-ui](explore-ui/SKILL.md) | `$explore-ui` Compare three ways to show unanswered questions. |
| [coding](coding/SKILL.md) | `$coding` Implement option B and verify that it survives a reload. |
| [handoff](handoff/SKILL.md) | `$handoff` Prepare a brief for the next thread. |
| [linear-ticket](linear-ticket/SKILL.md) | `$linear-ticket` File a ticket for the missing empty state. |
| [pr-description](pr-description/SKILL.md) | `$pr-description` Write the description of my current PR. |
| [challenge-me](challenge-me/SKILL.md) | `$challenge-me` Every new customer should start with a free trial. |
| [animate-flow](animate-flow/SKILL.md) | `$animate-flow` Show how an order moves from checkout to delivery. |
| [model-domain](model-domain/SKILL.md) | `$model-domain` What are books, copies and loans, and how do they relate? |
| [video-editor](video-editor/SKILL.md) | `/video-editor` Tighten this screen recording and replace my voice. |
| [orchestration-mode](orchestration-mode/SKILL.md) | `/orchestration-mode model:codex/gpt-6.2-sol` Build the settings page. |

Interactive previews use T3 Code when available. Ticket creation requires Linear access. `pr-description` needs the GitHub CLI (`gh`), signed in.

`video-editor` turns a screen recording into a shorter walkthrough with an AI voice and optional drawings. It runs locally on macOS and downloads its speech models on first use. Install it for Claude Code:

```sh
npx skills add makh1102/skills -a claude-code -g --skill video-editor
```

`orchestration-mode` makes the model you talk to manage and review agents of another model. It needs T3 Code, which provides the delegation tools and the model tag. Without a tag, Claude manages `codex/gpt-6.2-sol` agents and Codex manages `claudeAgent/claude-sonnet-5-6` agents. Install it for both:

```sh
npx skills add makh1102/skills -a claude-code codex -g --skill orchestration-mode
```

For a pre-implementation interview, install [Matt Pocock’s grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) separately.

```sh
npx skills add mattpocock/skills -a codex -g --skill grill-me
```

## Deep design reviews with Codex

For deep design reviews with `$coding`, install [software-design-philosophy](https://github.com/wondelai/skills/tree/main/software-design-philosophy) separately. The install above does not include it. Run this once per machine.

```sh
npx skills add wondelai/skills -a codex -g --skill software-design-philosophy
```

In a new Codex thread, try either prompt.

- **Review only** — `$software-design-philosophy Review the current diff for complexity leaking across module boundaries. Point to concrete examples and suggest simpler interfaces. Leave the code unchanged.`
- **Implement and review** — `$coding Implement the agreed change, then use $software-design-philosophy for a deep design review. Fix in-scope findings and rerun the affected tests.`
