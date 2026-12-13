# Install VV Skills as a plugin

Use the plugin for the entire collection. For individual skills, use the
[Skills CLI](README.md) instead. Avoid installing both in the same client:
you may see two copies of each skill.

## Get the local marketplace

Download **vv-marketplace** from a successful `main` run of
[Check skills](https://github.com/osovv/vv-skills/actions/workflows/check.yml?query=branch%3Amain).
Sign in to GitHub to download the artifact. Extract it to a new, permanent directory,
including hidden files. Set `market` to the absolute path containing `.agents/`,
`.claude-plugin/` and `plugins/`, for example:

```sh
market="$HOME/vv-marketplace"
```

Alternatively, build the same directory from source with Git and Python 3.10+:

```sh
git clone https://github.com/osovv/vv-skills.git
cd vv-skills
market="$HOME/vv-marketplace"
python3 -B .github/build_marketplace.py "$market"
```

The builder reads committed skills from `HEAD` and won't overwrite an existing
directory. Register the **built directory**, not the source repository. This keeps
contributor tools, trials and example answers out of the plugin.

## Install in your client

Run only the commands for your client. These are local installations, not listings
in the vendors' public catalogs. Keep the directory: some clients read it directly.

### Claude Code

```sh
claude plugin marketplace add "$market"
claude plugin install vv-skills@osovv
```

Start a new session and look for `/vv-skills:vv-review` in the command menu.

### Codex

```sh
codex plugin marketplace add "$market"
codex plugin add vv-skills@osovv
codex plugin list
```

### GitHub Copilot CLI

```sh
copilot plugin marketplace add "$market"
copilot plugin install vv-skills@osovv
```

Copilot reads the local plugin directly. Check `/skills` in a new session.

### Antigravity CLI

Point `agy` at the plugin itself, not the marketplace root:

```sh
agy plugin install "$market/plugins/vv-skills"
agy plugin list --json
```

Look for `vv-skills` and its list of skills.

### Updates

Each download or build is a snapshot, not a subscription to `main`. For a new
revision, extract or build into a fresh directory. Uninstall `vv-skills` in the
client, remove the old local `osovv` marketplace if registered, then repeat the
install using the new path. Keep the old directory until all clients have switched.

## DeepSeek Harness

No marketplace download is needed. From your project, install the Markdown
skills in [the project directory Harness reads](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md):

```sh
npx skills@1.10.1 add osovv/vv-skills -a universal --skill '*' -y
```

Check for `.agents/skills/vv-review/SKILL.md`. This directory is shared with
other compatible agents in the project. This is not a `dsh plugin` package.
