# Contributing to VV Skills

## Change a skill

Keep each skill in `skills/vv-<name>/`. The `name` in `SKILL.md` must match the directory. Describe when to use the skill and keep supporting files beside it in `references/`.

Use the host's available tools rather than requiring a particular plugin or named agent. If the task needs a capability the host lacks, say what cannot be done. For example, a self-review cannot satisfy a requirement for independent review.

Update the [skill index](README.md) when adding or renaming a skill. Record user-visible changes under [Unreleased](CHANGELOG.md#unreleased). In the PR, include a prompt you tried, the expected result, what you observed, and any untested cases.

## Local checks

Use Python 3 with PyYAML, Node.js 22.20+, npm, Git, and `diff`. Run `python3 .github/check.py` from the checkout. The install test uses a temporary project and compares the installed files for Codex and Claude Code with `skills/`.

For review, verification and acceptance changes, use the [quality skill trials](evals/quality.md)
to exercise actual decisions. Keep expected answers outside the agent's prompt.

For codebase design, use the [paired design trials](evals/design.md). Run
`node --test evals/design.test.mjs` to verify the fixture, then evaluate the agent separately.

## Versioning

The Skills CLI installs from Git. Keep `main` ready to use: unpinned users can pick up changes before a GitHub Release. A release tags the whole collection, not individual skills. There is no npm publish step.

Start at `v0.1.0`. Use patch releases for compatible fixes and minor releases for additions. Before 1.0, use a minor release for breaking changes and label them explicitly. From 1.0 onward, breaking changes require a major release. Treat skill names, required tools, approval steps, and the paths and formats of saved work as compatibility boundaries.

## Cut a release

1. Review `CHANGELOG.md`. Move the pending notes under `## vX.Y.Z — YYYY-MM-DD`, leave an empty `## Unreleased` above them, and include migration steps for incompatible changes. Merge the notes into `main`.
2. Select the exact commit on `main` with a passing **Check skills** run. Check the diff since the previous tag for host-specific dependencies. Exercise changed workflows in a real agent; the automated checks verify installation, not agent behavior.
3. In GitHub Releases, create a draft for that commit with the new `vX.Y.Z` tag. Use the matching changelog section as the release notes. Check the target SHA and publish only when approved. Never move a published tag.
4. In a clean project, run `npx skills@1.10.1 add osovv/vv-skills@vX.Y.Z --list` with the actual tag. Compare the list with the tagged README.
