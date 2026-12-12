# VV Skills

VV Skills gives coding agents reusable instructions for planning, building and reviewing
changes in your repository. You can use them with Codex, Claude Code and other tools that
support [Agent Skills](https://agentskills.io/).

Suppose you ask for a CSV export of invoices. The agent should find the existing billing
query, check that each customer sees only their own invoices, and show you the evidence.
VV helps you set those expectations once so you don't have to repeat them in every session.

## Set up your project

From your repository, install the skills you want:

```sh
npx skills add osovv/vv-skills
```

Start with [vv-setup-project](skills/vv-setup-project/SKILL.md). Try this prompt:

> Use vv-setup-project to see how we review and test changes. Which rules do we already
> enforce? Show me one important gap and how you'd check it before changing any files.

The agent inspects your code, tests, CI and project guidance. Once you approve a proposal,
it builds the agreed checks and demonstrates them on a failing case and a valid one.
It uses existing project docs where possible. If needed, `REVIEW.md` explains what to watch
for and `VERIFICATION.md` tells the next agent how to check it.

**Setup is optional.** You can review, verify, accept or audit work without a VV spec or plan.

## Take a change from idea to code

For work that needs agreement before implementation, use these three steps:

1. [vv-spec](skills/vv-spec/SKILL.md) asks about requirements and trade-offs, then drafts a spec for your approval.
2. [vv-plan](skills/vv-plan/SKILL.md) turns the approved spec into tasks with acceptance criteria and checks.
3. [vv-execute](skills/vv-execute/SKILL.md) implements the approved plan, verifies each change and commits when authorized.

For a design decision, use [vv-codebase-design](skills/vv-codebase-design/SKILL.md) on its own.
It starts with a direct procedure and asks which details a new abstraction would hide from
callers. Sometimes the best answer is to keep the code as it is. Project contracts take
precedence over [design preferences](skills/vv-codebase-design/references/sources.md).

## Review a pull request

Review, verification and acceptance answer different questions. Ask for the one you need.

| Skill | Example request |
| --- | --- |
| [vv-review](skills/vv-review/SKILL.md) | “Review this PR against the issue. Did we introduce a regression or duplicate an existing query?” |
| [vv-verify](skills/vv-verify/SKILL.md) | “Run the export for two test customers. Show me which invoices each file contains and what you couldn't verify.” |
| [vv-accept](skills/vv-accept/SKILL.md) | “Compare the result with the original request. Are all the requirements met and the required reviews complete?” |

Review is read-only. Duplicating a query you could reuse blocks the change even if the tests
pass. An unrelated old bug in the same file doesn't. After a fix, the reviewer checks the
original blockers and the effects of the correction. The agent coordinating the work can
accept it with minor notes outstanding.

## Look beyond one change

Use [vv-audit](skills/vv-audit/SKILL.md) to investigate a whole system, a domain or the
interaction between changes. It includes existing problems, even in code nobody touched
recently. Like review, an audit reports findings without editing files.

> Trace invoice data through the API, cache and background jobs. Where could one customer
> see another customer's invoices? Separate confirmed failures from open questions.

To keep a problem for later, ask [vv-findings](skills/vv-findings/SKILL.md) to record it in
`.vv/findings/`. Only unresolved records stay in the tree. After a verified fix, close the
record and use `git log -p -- .vv/findings/` to see its history.

If the same issue keeps coming back, [vv-verification](skills/vv-verification/SKILL.md)
helps you [build a check that catches it](skills/vv-verification/references/create-your-verification-stack.md).
Use [vv-improve-context](skills/vv-improve-context/SKILL.md) to find stale guidance and
turn recurring rules into automated checks with your approval.

## Design, writing and handoffs

| I want to… | Use |
| --- | --- |
| Design or audit a UI for consistency and accessibility | [vv-ui-design-principles](skills/vv-ui-design-principles/SKILL.md) |
| Write documentation, PR descriptions or reports | [vv-write-for-humans](skills/vv-write-for-humans/SKILL.md) |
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

</details>

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
