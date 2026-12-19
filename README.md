# VV Skills

[![Check skills](https://github.com/osovv/vv-skills/actions/workflows/check.yml/badge.svg)](https://github.com/osovv/vv-skills/actions/workflows/check.yml)
[![skills.sh](https://img.shields.io/badge/skills.sh-vv--skills-161b22)](https://skills.sh/osovv/vv-skills)
[![License: MIT](https://img.shields.io/badge/license-MIT-18745c)](LICENSE)

**Today's code is tomorrow's example.**

VV Skills is my [engineering philosophy](ENGINEERING_PHILOSOPHY.md) in a set of
portable [Agent Skills](https://agentskills.io/). I want the next agent to find
the right operation, change it without copying a workaround, and check the result
without borrowing my terminal.

I prefer a readable procedure to a class per step, tests of real collaborators
to mocks of private methods, and a working command to another reminder in `AGENTS.md`.
Those preferences guide open choices. They don't override your project's rules.

[Why I build VV Skills](docs/product/positioning.md) · [Product principles](docs/product/principles.md)

## Installation

Run this in your repository and select the skills you need:

```sh
npx skills add osovv/vv-skills
```

No setup or workflow migration required. For the whole collection, expand your
client below. Use one installation method per client to avoid duplicates.

<details>
<summary><strong>Claude Code</strong></summary>

```sh
claude plugin install vv-skills --marketplace osovv/vv-skills
```

In a new session, try `/vv-skills:vv-review`. To update, run
`claude plugin marketplace update osovv` then `claude plugin update vv-skills@osovv`.

</details>

<details>
<summary><strong>Codex</strong></summary>

```sh
codex plugin marketplace add osovv/vv-skills
codex plugin add vv-skills@osovv
```

Check `codex plugin list` for `vv-skills@osovv`. To refresh the catalog,
run `codex plugin marketplace upgrade osovv`.

</details>

<details>
<summary><strong>OpenCode V2</strong></summary>

```sh
opencode plugin add github:osovv/vv-skills#main
```

Try `@vv-review`. This installs a global server plugin. Keep `#main` for
[automatic updates](https://opencode.ai/docs/plugins/#manage) at startup and
every 24 hours. To update just VV Skills now:

```sh
opencode plugin update github:osovv/vv-skills#main
```

Use `opencode plugin list` to see the installed revision. If you only want
Markdown files without running a plugin, use the Skills CLI above instead.

</details>

<details>
<summary><strong>GitHub Copilot CLI</strong></summary>

```sh
copilot plugin marketplace add osovv/vv-skills
copilot plugin install vv-skills@osovv
```

Check `/skills` in a new session. To update, run `copilot plugin update vv-skills@osovv`.

</details>

<details>
<summary><strong>Antigravity CLI</strong></summary>

```sh
agy plugin install https://github.com/osovv/vv-skills/tree/main/skills
```

Check `agy plugin list --json` for `vv-skills`. To update, reinstall from the same URL.

</details>

<details>
<summary><strong>DeepSeek Harness and other clients that read .agents/skills</strong></summary>

```sh
npx skills@1.10.1 add osovv/vv-skills -a universal --skill '*' -y
```

Run this in your project. It writes files such as `.agents/skills/vv-review/SKILL.md`
to a shared directory, not a `dsh` plugin. Use the Skills CLI update commands below.

</details>

## Where to start

**Try it where you keep stepping in.** If your agent can start a server but
you still have to tell it which build is running or where the logs went, ask:

```text
Use $vv-setup-project to assess how two checkouts can run side by side.
Can each agent identify its own server, test data and logs? Propose changes first.
```

Or start with a decision in your current work:

| What keeps happening? | Ask your agent |
|---|---|
| Every change adds another layer. | Use `$vv-codebase-design` to walk this operation in execution order. Which decisions do these layers actually hide? |
| The suite passed but the feature broke. | Use `$vv-verification` to explain why our checks missed this regression and where you'd catch it. |
| Agents keep following an obsolete example. | Use `$vv-improve-context` to trace the instructions and examples a newcomer finds. What leads them astray? |

### Other ways to use VV

| I want to… | Start with |
|---|---|
| Record project rules or help an agent run and diagnose the application | [vv-setup-project](skills/vv-setup-project/SKILL.md) |
| Find regressions before merging a PR | [`vv-review`](#check-a-change) |
| Check whether a feature actually works | [`vv-verify`](#check-a-change) |
| Look for recurring defects across a subsystem | [`vv-audit`](#deep-review-and-audits) |
| Plan and implement a larger change | [`vv-spec` → `vv-plan` → `vv-execute`](#design-and-build-a-change) |
| Simplify what we just built | [`vv-simplify`](#design-and-build-a-change) |

You can review, verify, accept or audit work without a VV spec or plan.
To set up project rules, ask:

```text
Use $vv-setup-project to document our code review rules and set up checks for this repo.
```

The agent inspects your code, tests and CI before proposing changes. Once you approve,
it records the rules in your project docs and shows which failures the new checks catch.

An **Agent Harness** gives an agent a repeatable way to run the application,
perform a real operation and diagnose the result. Sometimes the missing piece
is a command. Sometimes the command works and the example everyone finds is wrong.

## Design and build a change

[vv-codebase-design](skills/vv-codebase-design/SKILL.md) helps your agent design code that's
easier to understand, reuse and change.

For larger changes, you can work in three steps:

1. [vv-spec](skills/vv-spec/SKILL.md) asks about requirements and trade-offs, then drafts a spec for your approval.
2. [vv-plan](skills/vv-plan/SKILL.md) turns the approved spec into tasks with acceptance criteria and checks.
3. [vv-execute](skills/vv-execute/SKILL.md) implements the approved plan, verifies each change and commits when authorized.

Once the change works, ask [vv-simplify](skills/vv-simplify/SKILL.md) to try a simpler
implementation and check that it preserves the required behavior. It needs a checkpoint
commit before editing. For advice without edits, ask `vv-codebase-design` instead.

## Check a change

| Your question | Skill | What you get |
| --- | --- | --- |
| What did this change break or miss? | [vv-review](skills/vv-review/SKILL.md) | **Findings** from inspecting the diff and affected code, with blockers separated from minor notes. |
| Does it work as intended? | [vv-verify](skills/vv-verify/SKILL.md) | **Evidence** from running checks: what worked, what failed and what remains untested. |
| Is the task complete? | [vv-accept](skills/vv-accept/SKILL.md) | **A decision** based on the original requirements, review findings and evidence: accept, request changes or flag missing proof. |

A clean review means the reviewer found no blockers. If a required check is still missing,
the task can pass review while `vv-accept` returns **inconclusive**.

### Example: verifying a real fix

In [PR #8](https://github.com/osovv/vv-skills/pull/8), this repository's trial
reporter needed to reject comparisons between unrelated runs. A prompt for that change:

```text
Use $vv-verify to check that the reporter rejects a baseline for one task paired
with a candidate for another. Does it print misleading totals before it fails?
```

The [regression test](evals/test_run.py) pairs `Caption-1-base` with `Caption-2-candidate`.
Before the fix, the reporter printed totals and exited successfully. With the fix,
it exits with code `1`, reports `Caption-1: incomplete trial pair; expected base and candidate`
and writes nothing to standard output. Checking only the exit code would miss a report
that printed totals before failing.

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

When the same problem returns, look beyond the last diff. Trace what led
people or agents to repeat it, fix the cause, then try the original task again.
If the project now prevents the mistake, retire the redundant reminder.

| I want to… | Use |
| --- | --- |
| Track unresolved review findings in Git and group them for cleanup | [vv-findings](skills/vv-findings/SKILL.md) |
| Design a verification stack with live acceptance scenarios and automated checks | [vv-verification](skills/vv-verification/SKILL.md) |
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
<summary>Update skills installed with the Skills CLI</summary>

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
