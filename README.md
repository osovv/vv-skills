# VV Skills

An opinionated collection of [Agent Skills](https://agentskills.io/) for software engineering.

```sh
# Install
npx skills add osovv/vv-skills

# Update the skills you already installed
npx skills@1.10.1 update --source osovv/vv-skills

# Update and install all missing VV skills in this project
npx skills@1.10.1 update --project --source osovv/vv-skills --discover
```

Use `--discover` only if you want the whole collection, even if you originally selected
just one skill. For a global installation, replace `--project` with `--global`.

Use each skill on its own. No setup, plan package or particular agent runtime is required
for review, verification, acceptance or audit.

## Which question are you answering?

| Skill | Question |
| --- | --- |
| [vv-review](skills/vv-review/SKILL.md) | What did **this change** break, duplicate or leave out? Read-only, including deep PR reviews and scoped re-reviews. |
| [vv-verify](skills/vv-verify/SKILL.md) | What actually happens? Run checks against the delivered behavior and report the evidence and gaps. |
| [vv-accept](skills/vv-accept/SKILL.md) | Did we get what we asked for? The controller checks the result against the agreement and required gates. |
| [vv-audit](skills/vv-audit/SKILL.md) | Where can **the system** fail? Investigate a domain, interactions across changes or the whole project, including existing problems. |
| [vv-findings](skills/vv-findings/SKILL.md) | Which problems are still open? Reconcile shared findings, group cleanup work and close verified fixes in Git. |

Review, verification and acceptance are separate jobs, not three mandatory agents. A PR can
pass with notes. The first unnecessary duplicate of an existing compatible implementation
blocks delivery; a bug that merely happens to be nearby does not. After a fix, check the
blockers and the effects of the correction, not the whole project again.

For a wider look, ask for an audit: “Trace tenant isolation across storage, background jobs
and caches.” A time window is optional. Neither a review nor an audit writes files. To keep
confirmed debt, explicitly ask to record it under `.vv/findings/`. Only unresolved records
live in the tree. Use `git log -p -- .vv/findings/` for the history, including closures.

## Project environment and design

| Skill | What it does |
| --- | --- |
| [vv-setup-project](skills/vv-setup-project/SKILL.md) | Discovers existing conventions, agrees on missing protections, then builds and exercises the approved checks and guidance. |
| [vv-codebase-design](skills/vv-codebase-design/SKILL.md) | Compares a direct procedure with alternatives for domain models, state, effects, queries, modules and reuse. Keeping the current design can be the right answer. |
| [vv-verification](skills/vv-verification/SKILL.md) | Designs checks and oracles, or [builds a verification stack](skills/vv-verification/references/create-your-verification-stack.md) with runnable commands and a claim map. |
| [vv-improve-context](skills/vv-improve-context/SKILL.md) | Detects drift in project guidance and moves recurring mechanical rules into checks with approval. |

Setup adapts to existing project files. `REVIEW.md` describes local risks and rules;
`VERIFICATION.md` maps claims to checks. Use existing equivalents where available. Local
skills, UI guidance and architecture notes are optional, not a generated directory structure.

For design, start with a concrete decision: “Does this import need to be split? Who can
observe the mutations?” VV favors readable procedures, private working data and explicit
effects. These are defaults, not gates. Project contracts take precedence. The
[design notes](skills/vv-codebase-design/references/sources.md) explain the trade-offs.

## Planning, delivery and communication

| Skill | What it does |
| --- | --- |
| [vv-spec](skills/vv-spec/SKILL.md) | Asks about requirements and design trade-offs, then drafts a spec for approval. |
| [vv-plan](skills/vv-plan/SKILL.md) | Breaks an approved spec into tasks with dependencies and acceptance criteria. |
| [vv-execute](skills/vv-execute/SKILL.md) | Implements an approved plan, verifies each change, and commits when authorized. |
| [vv-ui-design-principles](skills/vv-ui-design-principles/SKILL.md) | Designs and audits interfaces for visual consistency and accessibility. |
| [vv-write-for-humans](skills/vv-write-for-humans/SKILL.md) | Drafts and edits docs, PR descriptions, and reports while preserving meaning. |
| [vv-write-for-agents](skills/vv-write-for-agents/SKILL.md) | Writes project instructions, delegation prompts, and skills with checkable outcomes. |
| [vv-reflect](skills/vv-reflect/SKILL.md) | Turns lessons from a session into proposed runbooks or changes to project guidance. |
| [vv-handoff](skills/vv-handoff/SKILL.md) | Records decisions and unfinished work for the next session. |

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
