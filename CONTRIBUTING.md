# Contributing to VV Skills

## Change a skill

Before changing behavior, read [Designing a VV skill](SKILL-DESIGN.md). Identify the
decision that should change and a nearby case that should keep working.

Keep each skill in `skills/vv-<name>/`. The `name` in `SKILL.md` must match the directory. Describe when to use the skill and keep supporting files beside it in `references/`.

Use the host's available tools rather than requiring a particular plugin or named agent. If the task needs a capability the host lacks, say what cannot be done. For example, a self-review cannot satisfy a requirement for independent review.

Update the [skill index](README.md) when adding or renaming a skill. Record user-visible changes under [Unreleased](CHANGELOG.md#unreleased).

### Keep the README useful to a first-time reader

Explain what the collection does and why someone would use it. Lead with a short install
command and optional project setup. Address prompts to the reader's agent, not a specific
client. Help readers choose between similar skills by naming the result each returns.
Keep the method and its trade-offs in the skill and its references.

## Local checks

Use Python 3.10+ with PyYAML, Node.js 22.20+, npm, Git and `diff`. From the checkout:

```sh
SKILLS_BASE=main python3 -B .github/check.py
python3 -B -m unittest discover -s .github
python3 -B -m unittest discover -s evals
node --test evals/design.test.mjs
python3 evals/quality_fixture.py
```

Omit `SKILLS_BASE` for an inventory without a comparison. The check compares a temporary
Codex and Claude Code installation with `skills/`. It checks local Markdown targets and
heading links, direct routes to guides, and sibling IDs. Use inline links and ordinary
`#` headings. Keep example links in code spans or fenced blocks. The PR summary shows
description, body and reference sizes and changes in sibling mentions. Sizes and graph
changes are informational: a mention isn't necessarily a load.

For a behavior change, choose [trials](evals/README.md) for the risks. Try a case where
the skill should act, a counterexample that exposes a wrong decision, and a nearby valid
case it should leave alone. Grade the recommendation **and**
the obligations it introduces. Would a proposed test reject a different correct implementation?
For example, transferring ownership permits reusing a list; it doesn't require returning the
same object.

For review, verification and acceptance changes, use the [quality skill trials](evals/quality.md)
to exercise actual decisions. Keep expected answers outside the agent's prompt.

For codebase design, use the [paired design trials](evals/design.md). Run
`node --test evals/design.test.mjs` to verify the fixture, then evaluate the agent separately.
See the [design prompt experiment](evals/design-priming.md) for a comparison of wording variants.

For visual explanations and delivery reports, use the [presentation trials](evals/presentation.md).
Check the agent's choice of medium and claims separately from the rendered artifact.

For changes to instruction length or reference loading, run [paired context trials](evals/context.md).
Compare what the agent actually loaded for the same task, not just the size of `SKILL.md`.

## Before recommending a merge

- Explain the previous failure, intended behavior and preserved boundaries. For a behavior
  change include a prompt, expected result, what actually happened and any new obligations.
- Identify the tested commit or content hash and client/model for agent trials. Recheck
  affected cases when inputs change. Separate package checks, actual behavior and discovery.
- Report regressions, first attempts versus repairs, missing checks and residual risk.
  Inspect resulting artifacts and side effects. An unresolved violation of a required
  boundary blocks a recommendation; missing required evidence isn't a pass.
- Explain material context or tool-call changes. A shorter prompt isn't an improvement
  if it loses necessary behavior. Don't generalize from a single run.

Scale the evidence to the change. A docs-only correction can cite the checked command
or link instead of a model run.

## Versioning

The Skills CLI installs from Git. Keep `main` ready to use: unpinned users can pick up changes before a GitHub Release. A release tags the whole collection, not individual skills. There is no npm publish step.

Start at `v0.1.0`. Use patch releases for compatible fixes and minor releases for additions. Before 1.0, use a minor release for breaking changes and label them explicitly. From 1.0 onward, breaking changes require a major release. Treat skill names, required tools, approval steps, and the paths and formats of saved work as compatibility boundaries.

## Cut a release

1. Review `CHANGELOG.md`. Move the pending notes under `## vX.Y.Z — YYYY-MM-DD`, leave an empty `## Unreleased` above them, and include migration steps for incompatible changes. Merge the notes into `main`.
2. Select the exact commit on `main` with a passing **Check skills** run. Check the diff since the previous tag for host-specific dependencies. Exercise changed workflows in a real agent; the automated checks verify installation, not agent behavior.
3. If skills were added, removed or renamed, [check the upgrade paths](#check-the-upgrade-paths)
   before publishing. A clean install alone doesn't show what existing users will get.
4. In GitHub Releases, create a draft for that commit with the new `vX.Y.Z` tag. Use the matching changelog section as the release notes. Check the target SHA and publish only when approved. Never move a published tag.
5. In a clean project, run `npx skills@1.10.1 add osovv/vv-skills@vX.Y.Z --list` with the actual tag. Compare the list with the tagged README.

### Check the upgrade paths

Use disposable projects and an isolated home. Point a temporary Git source at the previous
release (or the pre-change baseline). Track its default branch, not a pinned tag. Prepare two
full installations and two partial ones with just one retained skill each. Advance the test
branch to the candidate without changing the source URL.

- **Fresh install:** install all candidate skills in a clean project. Compare names with the
  candidate README and files with `skills/`.
- **Normal update:** in one full and one partial installation, run the [README](README.md)
  update command with `--project --source <test-source>`. Check that retained skills update
  without adding unselected skills. For removals or renames, compare prompts and remaining
  files with the migration notes.
- **Discovery:** run the same update with `--discover` in the other two installations. Compare
  both with the fresh install. Check for missing skills, obsolete copies and unwanted changes.

Record the CLI version, source revisions and observed differences. If the results disagree with
the documented behavior, resolve the discrepancy before publishing.
