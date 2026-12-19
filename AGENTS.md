# Working on VV Skills

Edit skills in this checkout, not in a client's installation. Only `skills/` ships.
Keep contributor tools, trial prompts, scorecards and generated answers outside `skills/`.

- Before proposing new skills, changing their responsibilities or deciding what belongs
  in the collection, read the [product positioning](docs/product/positioning.md) and
  [product principles](docs/product/principles.md).
- Before adding or revising a skill, read [SKILL-DESIGN.md](SKILL-DESIGN.md).
  For a behavior change, [choose trials](evals/README.md#what-to-test) before editing.
- Keep expected answers out of the evaluated agent's context. Don't run model trials
  without an agreed budget. Inspect the first answer and tool trace before grading repairs.
- Run the [local checks](CONTRIBUTING.md#local-checks). Use the
  [PR criteria](CONTRIBUTING.md#before-recommending-a-merge) before recommending a merge.
- For the root `README.md`, follow the [reader conventions](CONTRIBUTING.md#keep-the-readme-useful-to-a-first-time-reader).
- Follow the [release procedure](CONTRIBUTING.md#cut-a-release) only for a release.
  Approval to merge does not authorize publication.
