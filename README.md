# Skills

Install all five skills globally for Codex with the skills CLI.

```sh
npx skills add makh1102/skills -a codex -g --skill coding explore-ui investigate handoff linear-ticket
```

To install just one, keep only its name after `--skill`.

| Skill | Example prompt |
| --- | --- |
| [investigate](investigate/SKILL.md) | `$investigate` Trace how a customer question reaches the analytics dashboard. |
| [explore-ui](explore-ui/SKILL.md) | `$explore-ui` Compare three ways to show unanswered questions. |
| [coding](coding/SKILL.md) | `$coding` Implement option B and verify that it survives a reload. |
| [handoff](handoff/SKILL.md) | `$handoff` Prepare a brief for the next thread. |
| [linear-ticket](linear-ticket/SKILL.md) | `$linear-ticket` File a ticket for the missing empty state. |

Interactive previews use T3 Code when available. Ticket creation requires Linear access.

For a pre-implementation interview, install [Matt Pocock’s grill-me](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) separately.

```sh
npx skills add mattpocock/skills -a codex -g --skill grill-me
```

## Deep design reviews with Codex

For deep design reviews with `$coding`, install [software-design-philosophy](https://github.com/wondelai/skills/tree/main/software-design-philosophy) separately. The five-skill install above does not include it. Run this once per machine.

```sh
npx skills add wondelai/skills -a codex -g --skill software-design-philosophy
```

In a new Codex thread, try either prompt.

- **Review only** — `$software-design-philosophy Review the current diff for complexity leaking across module boundaries. Point to concrete examples and suggest simpler interfaces. Leave the code unchanged.`
- **Implement and review** — `$coding Implement the agreed change, then use $software-design-philosophy for a deep design review. Fix in-scope findings and rerun the affected tests.`
