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
