# Working on VV Skills

The shipped product is `skills/`. Edit the repository source, not a client's installed copy.
Keep contributor tooling, test prompts, scorecards and generated answers out of the installation.

- Before adding or revising a skill, use [SKILL-DESIGN.md](SKILL-DESIGN.md) to identify
  the decision that should change and the neighboring behavior that must survive.
- Before a behavior change, select the relevant [trials](evals/README.md). Keep expected
  answers outside the agent's context. Get agreement on a budget before spending on model runs.
- For local checks and PR evidence, follow [CONTRIBUTING.md](CONTRIBUTING.md#local-checks).
  Check the first result and the tool trace, not just the final diff or a corrected answer.
- For README changes, use the [reader conventions](CONTRIBUTING.md#keep-the-readme-useful-to-a-first-time-reader).
- For a release, follow [the release procedure](CONTRIBUTING.md#cut-a-release).
  Merge approval is not release approval.
