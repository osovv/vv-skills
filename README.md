# VV Skills

VV Skills is a collection of [Agent Skills](https://agentskills.io/) for Codex, Claude Code
and other coding agents.

Keep your project's engineering rules in the repository instead of repeating them in every
prompt. The skills help your agent follow those rules, plan changes and show whether the
finished work meets your requirements.

## Set up your project

Run this in your repository and select [vv-setup-project](skills/vv-setup-project/SKILL.md)
along with any other skills you want:

```sh
npx skills add osovv/vv-skills
```

Then ask your agent:

```text
Use $vv-setup-project to document our code review rules and set up checks for this repo.
```

The agent inspects your code, tests and CI before proposing changes. Once you approve,
it records the rules in your project docs and shows which failures the new checks catch.

**Setup is optional.** You can review, verify, accept or audit work without a VV spec or plan.

## Design and build a change

[vv-codebase-design](skills/vv-codebase-design/SKILL.md) helps your agent design code that's
easier to understand, reuse and change.

For larger changes, you can work in three steps:

1. [vv-spec](skills/vv-spec/SKILL.md) asks about requirements and trade-offs, then drafts a spec for your approval.
2. [vv-plan](skills/vv-plan/SKILL.md) turns the approved spec into tasks with acceptance criteria and checks.
3. [vv-execute](skills/vv-execute/SKILL.md) implements the approved plan, verifies each change and commits when authorized.

## Check a change

| Your question | Skill | What you get |
| --- | --- | --- |
| What did this change break or miss? | [vv-review](skills/vv-review/SKILL.md) | **Findings** from inspecting the diff and affected code, with blockers separated from minor notes. |
| Does it work as intended? | [vv-verify](skills/vv-verify/SKILL.md) | **Evidence** from running checks: what worked, what failed and what remains untested. |
| Is the task complete? | [vv-accept](skills/vv-accept/SKILL.md) | **A decision** based on the original requirements, review findings and evidence: accept, request changes or flag missing proof. |

A clean review means the reviewer found no blockers. If a required check is still missing,
the task can pass review while `vv-accept` returns **inconclusive**.

## Explain an idea or show what shipped

- [vv-show-me](skills/vv-show-me/SKILL.md) explains a concept, design choice or research
  finding visually, from a sketch in chat to an interactive HTML article.
- [vv-dossier](skills/vv-dossier/SKILL.md) shows what a task, PR or release delivered,
  with evidence and gaps. Ask before work starts if you want a before/after comparison.
  You can also ask about work someone else did.

Both work on their own. Set preferences in your personal or project instructions, or point
your agent to a report template there. No extra configuration is required.

## Deep review and audits

Use [vv-audit](skills/vv-audit/SKILL.md) for a deep review of a subsystem or the entire
codebase, including existing problems. Both review and audit are read-only.

## Maintain your project

| I want to… | Use |
| --- | --- |
| Track unresolved review findings in Git and group them for cleanup | [vv-findings](skills/vv-findings/SKILL.md) |
| Design or improve the project's checks and test strategy | [vv-verification](skills/vv-verification/SKILL.md) |
| Keep agent instructions and project guides in sync with the code | [vv-improve-context](skills/vv-improve-context/SKILL.md) |

## UI design, writing and handoffs

| I want to… | Use |
| --- | --- |
| Design or audit a UI for consistency and accessibility | [vv-ui-design-principles](skills/vv-ui-design-principles/SKILL.md) |
| Prepare a PR title and description with evidence and merge risks | [vv-pr](skills/vv-pr/SKILL.md) |
| Write or edit documentation, reports and other engineering prose | [vv-write-for-humans](skills/vv-write-for-humans/SKILL.md) |
| Write instructions, prompts or skills for agents | [vv-write-for-agents](skills/vv-write-for-agents/SKILL.md) |
| Turn a session's lessons into guidance or a runbook | [vv-reflect](skills/vv-reflect/SKILL.md) |
| Leave a handoff for the next session | [vv-handoff](skills/vv-handoff/SKILL.md) |

<details>
<summary>Update installed skills</summary>

```sh
# Update the skills you already installed
npx skills@1.10.1 update --source osovv/vv-skills

# Update and install all missing VV skills in this project
npx skills@1.10.1 update --project --source osovv/vv-skills --discover
```

Use `--discover` only if you want the whole collection, even if you originally selected
just one skill. For a global installation, replace `--project` with `--global`.

Discovery can add skills to `.agents/skills` without linking them in `.claude/skills`.
To add just the two presentation skills to Codex and Claude Code, or restore those links:

```sh
npx skills@1.10.1 add osovv/vv-skills --skill vv-show-me vv-dossier -a codex claude-code
```

</details>

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
