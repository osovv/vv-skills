# Create Your Verification Stack

## Contents

- [When to use](#when-to-use)
- [Discover the repository](#discover-the-repository)
- [Write VERIFICATION.md](#write-verificationmd)
  - Commands
  - Claim map
  - Environments and fixtures
  - Known gaps
  - Maintenance
- [Create the verification CLI](#create-the-verification-cli)
- [Decide whether a local skill adds value](#decide-whether-a-local-skill-adds-value)
- [The smallest useful stack](#the-smallest-useful-stack)
- [Never impose a framework](#never-impose-a-framework)
- [Keep it current](#keep-it-current)

Map claims to evidence and make the checks runnable from the repository's existing tools.
Inspect before changing anything. Agree on the checks, files, environment and write boundaries;
get explicit permission for new dependencies, CI changes or skill registration.

It is language-agnostic by design: discover what the project already uses, then record and wrap it.

What the stack consists of:

- `VERIFICATION.md` — the data: claim → oracle → command → evidence → gap → owner.
- Working checks exposed through the repository's own runner. Existing commands can be sufficient.
- A maintenance trigger and an owner for changes to each check and its documented contract.

## When to use

Use this reference when:

- The repository has no documented verification map.
- A new contributor or agent cannot tell which command proves which behavior.
- The suite is large, slow, or unclear, and nobody knows which tests are load-bearing.
- A change needs a verification plan for a language or stack the host skill has not seen.

Do not use it to impose a test framework. Use it to make the existing surface legible and runnable.

## Discover the repository

Read the repository before writing anything. Record what exists, not what you wish existed.

- **Languages and runtimes:** the languages, versions, and runtime managers actually declared by the
  project.
- **Package manager and task runner:** the lockfile, workspace layout, and the commands the project
  already uses.
- **Test runners:** unit, contract, integration, end-to-end, browser, property-based,
  model-checking, and eval tools. Note the exact command and the config file.
- **CI:** which jobs run on a change, which run nightly, which run on release, and which are
  required to merge.
- **Environments:** local, container, staging, production, sandboxes, and the credentials or
  fixtures needed to run each.
- **Observability:** logs, metrics, traces, screenshots, videos, and where they are stored.
- **Deployment:** build, migration, rollout, rollback, and smoke procedure.
- **Existing tests:** the directories, naming conventions, fixtures, and the tests that are known to
  be flaky or stale.
- **Skill loading convention:** how this repository loads agent skills — an explicit skills array in
  the agent config, an `.agents/skills` directory, or another tool-specific location. The generated
  skills must live where this repository expects them.
- **Known gaps:** what the project cannot verify today and why.

Ask the user only for information the repository cannot answer, such as a business property or an
environment you cannot inspect.

## Write VERIFICATION.md

Create `VERIFICATION.md` at the repository root unless the project already has a documented
verification location. Keep it short enough to read and specific enough to run.

```markdown
# Verification

## Commands

| Purpose | Command | Runtime | Required to merge |
|---|---|---|---|
| Unit and contract tests | `<the CLI command>` | `<seconds>` | yes |
| Integration tests | `<the CLI command>` | `<seconds>` | yes |
| Browser or end-to-end | `<the CLI command>` | `<seconds>` | nightly |
| Smoke against staging | `<the CLI command>` | `<seconds>` | release |
| Lint and types | `<the CLI command>` | `<seconds>` | yes |

## Claim map

| Claim | Oracle | Command | Evidence | Residual gap | Owner |
|---|---|---|---|---|---|
| A user can complete the checkout flow | Browser test plus screenshot | `<command>` | Screenshot and trace | Payment sandbox differs from production | Payments |
| An expired card creates no charge | Contract test plus recorded provider request | `<command>` | Test output and request body | Provider sandbox only | Payments |
| A migration preserves existing rows | Migration test plus rehearsal on a copy | `<command>` | Row counts and checksum | Production data volume not reproduced | Data |

## Environments and fixtures

- Local:
- CI:
- Staging:
- Sandbox providers:
- Secrets or variables:

## Known gaps

- `<gap>` — why it exists, what would close it, and who owns it.

## Maintenance

- Stale-test review: `<cadence or trigger>`
- Flaky-test quarantine: `<location>`
- Mutation or kill-matrix audit: `<scope and cadence>`
- Incident-to-regression rule: `<where the test is added>`

Last reviewed: `<date>`
```

Adapt the sections; do not invent commands. If a command does not exist, write `missing` and record
the gap.

## Create the verification CLI

Prefer thin CLI entry points over long prose. A command that produces evidence is testable,
reusable, and cheaper for an agent than a wall of instructions.

- Use the repository's own runner: package scripts, a Makefile or justfile, a scripts directory, or
  the language's standard task runner.
- Expose one command per level you actually use — for example unit, contract, integration, e2e,
  smoke — or a single command with a level argument.
- Each command must exit nonzero on failure and print where the evidence artifact landed (report
  path, screenshot directory, trace) when one exists.
- Do not add a new framework or dependency to satisfy this; wrap what already runs.
- Record commands and prerequisites in `VERIFICATION.md` or its maintained equivalent.

Run each agreed entry point. For a new guard use a broken fixture and a valid neighbor. Inspect
the reason for rejection, the successful outcome and the runner's exit codes, not just the tool's
output. Keep proof and missing protections distinct. A typecheck that lets the bad case through
cannot be the sole evidence for that property.

## Decide whether a local skill adds value

Default to **no generated local skills**. A contributor can use the map and commands directly;
`vv-verify`, when installed, selects and runs the relevant ones. Don't require a global install.

Offer a local procedure when the project needs special environment setup, fixture orchestration,
artifact inspection or safe cleanup that a command and map can't express, or when the maintainer
specifically requests standalone local skills. Reuse existing procedures and the host's real
discovery mechanism. Keep commands and expectations at the maintained source, not copied into
prompts. Preserve existing `verify` and `maintain-verification` skills unless explicitly asked
to change them. Show proposed files and registration, obtain approval, then check discovery and
exercise the procedure, including cleanup. Never edit global configuration.

## The smallest useful stack

Start with one consequential property and a check that distinguishes the intended behavior from
a real failure. Expand to the agreed risks: contracts, interactions, critical journeys, deployment,
architecture or regression cases. Don't require a browser flow for a library or a database for a
CLI that doesn't store data. Document actual commands, triggers and gaps.

Add a property or model check when a quantified or stateful claim appears. Add an eval when the
target is probabilistic. Do not add a layer just because a pyramid diagram has it.

## Never impose a framework

- Use the project's existing runner, fixtures, and conventions.
- Do not add a dependency to satisfy this reference.
- Do not rewrite a working suite into a preferred style.
- Do not introduce a browser, a database, or a container the project does not already use.
- Any CLI or local procedure wraps what exists rather than replacing it.
- If the project has no runner, propose the smallest one that fits the stack and ask before adding
  it.

The skill travels across stacks; the repository's own commands are the source of truth.

## Keep it current

- Reconcile the map with real checks after incidents, changed contracts, tooling changes or drift.
- Update the claim map when a requirement, interface, or environment changes.
- Remove claims that no longer matter; do not let the map become a museum.
- Re-run the CLI commands after a tool or runtime upgrade.
- Record the evidence location, not just "tests pass".
- Treat the map, commands and any local procedures as code: reviewed, owned and versioned together.
