# VV Skills

An opinionated collection of [Agent Skills](https://agentskills.io/) for software engineering.

```sh
# Install
npx skills add osovv/vv-skills

# Update
npx skills@1.10.1 update --source osovv/vv-skills
```

| Skill | What it does |
| --- | --- |
| [vv-spec](skills/vv-spec/SKILL.md) | Asks about requirements and design trade-offs, then drafts a spec for approval. |
| [vv-plan](skills/vv-plan/SKILL.md) | Breaks an approved spec into tasks with dependencies and acceptance criteria. |
| [vv-execute](skills/vv-execute/SKILL.md) | Implements an approved plan, verifies each change, and commits when authorized. |
| [vv-verification](skills/vv-verification/SKILL.md) | Chooses checks for a change or [builds a verification stack](skills/vv-verification/references/create-your-verification-stack.md) with a project CLI and two local skills. |
| [vv-review](skills/vv-review/SKILL.md) | Reports bugs, regressions, and gaps against a spec without editing code. |
| [vv-ui-design-principles](skills/vv-ui-design-principles/SKILL.md) | Designs and audits interfaces for visual consistency and accessibility. |
| [vv-write-for-humans](skills/vv-write-for-humans/SKILL.md) | Drafts and edits docs, PR descriptions, and reports while preserving meaning. |
| [vv-write-for-agents](skills/vv-write-for-agents/SKILL.md) | Writes project instructions, delegation prompts, and skills with checkable outcomes. |
| [vv-improve-context](skills/vv-improve-context/SKILL.md) | Finds outdated project guidance and applies approved corrections. |
| [vv-reflect](skills/vv-reflect/SKILL.md) | Turns lessons from a session into proposed runbooks or changes to project guidance. |
| [vv-handoff](skills/vv-handoff/SKILL.md) | Records decisions and unfinished work for the next session. |

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
