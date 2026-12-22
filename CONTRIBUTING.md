# Contributing to VV Skills

## Change a skill

Use [Designing a VV skill](SKILL-DESIGN.md) when adding or revising a skill.
If the edit changes behavior, identify the decision to change and a similar case
where the current decision is right.

Keep each skill in `skills/vv-<name>/`. The `name` in `SKILL.md` must match the directory. Describe when to use the skill and keep supporting files beside it in `references/`.

Use the host's available tools rather than requiring a particular plugin or named agent. If the task needs a capability the host lacks, say what cannot be done. For example, a self-review cannot satisfy a requirement for independent review.

When adding, removing or renaming a skill, update the [skill index](README.md) and
[skills.sh groups](skills.sh.json). We list each shipped skill in exactly one group.
Also update the sorted paths in [the plugin manifest](skills/.claude-plugin/plugin.json).

`skills/` is the marketplace plugin root. Only the two plugin manifests and plugin README
sit alongside skill directories. CI and the trial runner accept only regular `SKILL.md`
and `references/*.md` files inside each skill directory, not symlinks or nested guides.
Record user-visible changes under [Unreleased](CHANGELOG.md#unreleased).

### Keep the README useful to a first-time reader

Explain what the collection does and why someone would use it. Lead with a short install
command and optional project setup. Address prompts to the reader's agent, not a specific
client. Help readers choose between similar skills by naming the result each returns.
Keep the method and its trade-offs in the skill and its references.

## Local checks

Use Python 3.10+ with PyYAML, Node.js 22.20+, npm, Git and `diff`. Run these commands
from the repository root. They don't call a model. The install check uses `npx` and
may need access to the npm registry.

```sh
SKILLS_BASE=main python3 -B .github/check.py
python3 -B -m unittest discover -s .github
npx --yes --package=@opencode/cli@2.5.1 -c 'python3 -B .github/check_opencode.py'
python3 -B -m unittest discover -s evals
node --test evals/design.test.mjs
python3 evals/quality_fixture.py
```

`.github/check.py` compares temporary Codex and Claude Code installations with the
working tree's `skills/`. It checks the index, metadata, local Markdown links and headings,
references listed in `SKILL.md` and mentions of other skill IDs. Use inline links and
`#` headings. Put example links in code spans or fenced blocks.

`SKILLS_BASE` selects the Git revision for the size and sibling-mention comparison.
Omit it if you only need the current inventory. The same report appears in the GitHub
Actions summary for a PR. These numbers don't gate CI or tell you what the agent loaded.

The tests check the tools and fixtures, not the agent's decisions. The last command prints
the path to a [temporary repository](evals/quality.md#single-skill-trials) for manual trials.
Remove only that temporary repository when you're done with it.

### Check native packaging

When changing plugin content, bump the same version in both `skills/.*-plugin/plugin.json`
files and `package.json`. Use a prerelease for development snapshots.
Codex and Copilot use the Claude plugin's explicit paths. A single `./` can install
successfully in Codex but expose no skills. Antigravity discovers skills under `./`.

Follow the [installation guide](README.md#installation) in disposable profiles,
substituting the candidate checkout or ref for `main`. Verify the discovered skills,
not just the install status. CI also provides `vv-marketplace` for local testing:
register the unpacked directory as a marketplace, or its `skills/` as the plugin.

OpenCode installs from Git, not the marketplace ZIP. The private package includes
the server adapter and Markdown skills, not the contributor tools. Keep the `files`
list in `package.json` narrow. The OpenCode check installs from a temporary Git
branch into an isolated profile, compares registered skills and references, then
updates a reference with the server running. It needs npm access but no model.

## Before recommending a merge

Run the [local checks](#local-checks). In the PR, explain what should change for
the user, what must stay the same and which revision you checked. If you changed
a command, link, package or fixture, try it and report the result.

### Do I need to run an agent?

No. Model trials are optional for both merges and releases. Only run them on
request with an agreed budget. Neither a missing trial nor the absence of a
trial budget blocks a merge or release.

Compare what the old and new instructions ask the agent to do. Pay particular
attention to when it must stop, seek approval or protect user data. Distinguish
what the text requires from what you observed an agent doing.

### What should I report?

If you ran [model trials](evals/README.md), report the client, model, prompt,
expected result, first reply and tool trace. Separate repairs from first attempts.
Compare the same tasks before claiming a measured improvement. Keep private inputs
out of the PR.

List skipped checks and remaining risks. Recheck affected cases after changes.
Don't recommend merging if a required check is missing or the change violates
a required boundary. The [release checks](#cut-a-release)
still apply separately.

## Versioning

The Skills CLI installs from Git. Keep `main` ready to use: unpinned users can pick up changes before a GitHub Release. A release tags the whole collection, not individual skills. There is no npm publish step.

Start at `v0.1.0`. Use patch releases for compatible fixes and minor releases for additions. Before 1.0, use a minor release for breaking changes and label them explicitly. From 1.0 onward, breaking changes require a major release. Treat skill names, required tools, approval steps, and the paths and formats of saved work as compatibility boundaries.

## Cut a release

1. Review `CHANGELOG.md`. Move the pending notes under `## vX.Y.Z — YYYY-MM-DD`, leave an empty `## Unreleased` above them, and include migration steps for incompatible changes. Merge the notes into `main`.
2. Select the exact commit on `main` with a passing **Check skills** run. Check the diff since the previous tag for host-specific dependencies. The automated installation checks don't establish agent behavior.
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
