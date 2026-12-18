---
name: vv-handoff
description: Use when asked to leave a Markdown handoff in the project for the next session or contributor. Record decisions, gaps and the next safe step from visible context only. Not history retrieval or routine working notes.
---

# Write a session handoff

Leave the next agent or contributor one Markdown note. Use only the visible conversation and
facts already known in this session. Do not investigate or verify anything during handoff.

## Workflow

1. Identify the main session goal. Derive a short, path-safe slug using lowercase words and hyphens.
2. Use the local date if already available in the session environment. Otherwise use the date
   visible in the system context.
3. Draft the note using the sections below. If evidence is missing, write “not collected in
   current session” rather than gathering it.
4. Replace tokens, API keys, passwords, cookies, private URLs, private headers, credentials,
   private keys, and similar sensitive values with `[REDACTED]`. When in doubt, redact.
5. Write exactly one file: `.vv/handoff/YYYY-MM-DD-<session-slug>/handoff.md`.
   If the directory exists, take the first unused suffix (`-2`, `-3`, …) on the directory name.
   Never overwrite an earlier handoff.

## Rules

- Do not reconstruct hidden, compacted, unavailable, or earlier conversations.
- Do not run shell commands, tests, lint, builds, Git queries, web searches, or repository scans.
  Do not inspect project files to fill gaps.
- Filesystem checks and creation are allowed only to choose and write the destination.
  Do not add a CLI, plugin, hook, automatic writer, or validator.

## Output

```markdown
# Handoff: Session goal

## Original request

State the user's goal as it appears in the conversation.

## Completed work

Describe what was finished during this session.

## Current state and decisions

Record what was agreed, why and what remains an assumption. Separate a technical
forecast from binding limits and pending approvals.

## Important files

List known changes and other relevant files.

## Commands and results

Include only checks, test results, Git status, and diffs already observed in this session.

## Blockers, risks, and unknowns

Record skipped checks, uncertainty, and what the next session must not assume.

## Next safe step

Give one concrete next action.
```

## Completion

Report the path to the saved note and state that no fresh commands or checks were run.
