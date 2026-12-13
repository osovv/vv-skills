# Create Your Verification Stack

## Contents

- [When to use](#when-to-use)
- [Discover the repository](#discover-the-repository)
- [Combine protections for one outcome](#combine-protections-for-one-outcome)
- [Design a live acceptance procedure](#design-a-live-acceptance-procedure)
- [Write VERIFICATION.md](#write-verificationmd)
  - Commands
  - Live acceptance
  - Claim map
  - Environments and fixtures
  - Known gaps
  - Maintenance
- [Create the verification CLI](#create-the-verification-cli)
- [Decide whether a local skill adds value](#decide-whether-a-local-skill-adds-value)
- [The smallest useful stack](#the-smallest-useful-stack)
- [Never impose a framework](#never-impose-a-framework)
- [Keep it current](#keep-it-current)

Map claims to evidence and make the checks runnable with the repository's existing tools.
A working stack consists of:

- `VERIFICATION.md` — claim → oracle → command or procedure → evidence → gap → owner.
- Runnable checks and a way to operate and inspect the product at the relevant boundaries.
  Existing commands and drivers can be sufficient.
- A maintenance trigger and an owner for changes to each check and its documented contract.

## When to use

Use this reference when:

- The repository has no documented verification map.
- A new contributor or agent cannot tell which command proves which behavior.
- The suite is large, slow, or unclear, and nobody knows which tests are load-bearing.
- A change needs a verification plan for a language or stack the host skill has not seen.

For advice, propose a map and checks without writing or running them. For implementation,
agree on the checks, files, environment and write boundaries before making changes. Obtain
explicit permission for new dependencies, CI changes or skill registration.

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
- **Environments:** local, container, staging, production, sandboxes, required fixtures and
  access prerequisites. Record variable names, never credential values.
- **Agent Harness:** tools the agent can use to operate and inspect a running product,
  such as a CLI, browser or supported API. Trace the route from launch to cleanup.
- **Observability:** logs, metrics, traces, screenshots, videos, and where they are stored.
- **Deployment:** build, migration, rollout, rollback, and smoke procedure.
- **Existing tests:** the directories, naming conventions, fixtures, and the tests that are known to
  be flaky or stale.
- **Local procedures:** if a project skill exists or is requested, check how the host discovers
  it before proposing any changes to its location or registration.
- **Known gaps:** what the project cannot verify today and why.

Ask the user only for information the repository cannot answer, such as a business property or an
environment you cannot inspect.

## Combine protections for one outcome

Start from an important outcome and work across the available levels. For example,
a user selects a display preference and expects it to survive reopening:

| Protection | Failure it can reveal | What it leaves open |
|---|---|---|
| Static check on supported choices | A caller passes an unsupported value | A valid choice might never be saved |
| Automated integration test through the settings interface and real storage | A fresh reader gets the old value after a save | The visible control might submit the wrong choice |
| Live acceptance through the running client | Selecting one option actually applies another after reopening | One run won't catch a regression on tomorrow's build |

Decide when each protection runs: on edits, in CI, on a relevant change, during
acceptance or in operation. For each approved addition, exercise it from the
documented starting state and inspect the evidence yourself. A stack is usable
when the next contributor can both run the recurring checks and investigate
outcomes the suite doesn't anticipate.

## Design a live acceptance procedure

Use the existing Agent Harness. Live means running the product, not using production.
If the agent can't start, drive or inspect it, name the missing capability and
propose the smallest setup change. For approved setup use `vv-setup-project` if
available; otherwise extend the project's supported tools within scope.

Write a procedure another agent can repeat. When authorized, run it yourself:

1. Confirm the build, environment and instance the client reaches. Use approved
   access and disposable data. Plan cleanup before changing state.
2. Choose a starting state that differs from success. Perform the actual consumer
   action, not a shortcut through setup. A direct request can diagnose a broken
   browser interaction but can't substitute for it.
3. Inspect the result and downstream effects. For the preference above, change it
   in the client and reopen the same profile. A success banner with the old value
   after reopening contradicts the claim. If reopening is blocked, report the gap.
4. Vary one relevant condition. Predict the outcome from the contract; flag
   unspecified behavior as a question. Correlate surprising results with traces.
5. Record the steps, observations and sanitized artifacts. Clean up only resources
   owned by the run and report failures, including incomplete cleanup.

Use exploration to resolve uncertainty rather than replaying an automated journey
by rote. Automation doesn't retire required live acceptance or human approval.

## Write VERIFICATION.md

Use the project's existing verification location, otherwise `VERIFICATION.md` at the root.
Adapt the example to the project's actual commands, owners and required gates. Omit irrelevant
rows. A repeatable interaction can be a valid procedure without a command. For a
required check with no usable path, write `missing` and describe the gap.

```markdown
# Verification

## Commands

| Purpose | Command | Runtime | When required |
|---|---|---|---|
| Integration and contract tests | `<the CLI command>` | `<seconds>` | before merge |
| Browser or end-to-end | `<the CLI command>` | `<seconds>` | nightly |
| Smoke against staging | `<the CLI command>` | `<seconds>` | release |
| Lint and types | `<the CLI command>` | `<seconds>` | before merge |

## Live acceptance

- When required and which build to use:
- Approved environment, driver, isolated starting state and cleanup:
- Consumer actions, expected observations and a distinguishing variation:
- What to inspect if the result is unclear and where to keep sanitized evidence:

## Claim map

| Claim | Oracle | Command or procedure | Evidence | Residual gap | Owner |
|---|---|---|---|---|---|
| Callers use supported options | Declared option set | `<static check>` | Diagnostic on invalid choice | Runtime input | Settings |
| Saved preference persists | Last saved selection | `<integration test>` | Fresh reader's value | Client wiring | Settings |
| Visible choice survives restart | User's selection | Live acceptance: reopen the same profile | Before and after values | One client only | Settings |
| A migration preserves existing rows | Migration test plus rehearsal on a copy | `<command>` | Row counts and checksum | Production data volume not reproduced | Data |

## Environments and fixtures

- Local:
- CI:
- Staging:
- Sandbox providers:
- Required variable names:

## Known gaps

- `<gap>` — why it exists, what would close it, and who owns it.

## Maintenance

- Stale-test review: `<cadence or trigger>`
- Flaky-test quarantine: `<location>`
- Mutation or kill-matrix audit: `<scope and cadence>`
- Incident-to-regression rule: `<where the test is added>`

Last reviewed: `<date>`
```

## Create the verification CLI

Prefer thin CLI entry points over long prose. A command that produces evidence is testable,
reusable, and cheaper for an agent than a wall of instructions.

- Use the repository's own runner: package scripts, a Makefile or justfile, a scripts directory, or
  the language's standard task runner.
- Expose one command per level you actually use — for example static, contract, integration, e2e,
  smoke — or a single command with a level argument.
- Each command must exit nonzero on failure and print where the evidence artifact landed (report
  path, screenshot directory, trace) when one exists.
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

- Reconcile the map with real checks after incidents or changes to requirements, interfaces,
  environments or tooling.
- Remove claims that no longer matter; do not let the map become a museum.
- Re-run the CLI commands after a tool or runtime upgrade.
- Record the evidence location, not just "tests pass".
- Treat the map, commands and any local procedures as code: reviewed, owned and versioned together.
