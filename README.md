# VV Skills

Keep your engineering workflow when you switch coding agents. Use individual skills to review a diff, test an assumption, or write a handoff. For larger changes, one agent can help you write a spec and another can pick up the approved plan.

## Get started

Choose the skills and agents you want with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add osovv/vv-skills
```

Try `vv-verification` on a change you’re working on:

> We now invalidate the cache when a file is renamed. Use vv-verification to check whether our tests would catch a stale entry under the old name.

The question is whether a test would **fail if the bug came back**. A test that reads the new name successfully can still miss a stale entry under the old one.

## From idea to implementation

1. [vv-spec](skills/vv-spec/SKILL.md) asks about the decisions that affect the design and writes a spec for your approval.
2. [vv-plan](skills/vv-plan/SKILL.md) turns the approved spec into tasks. Each task says what to change and how to check it.
3. [vv-execute](skills/vv-execute/SKILL.md) works through the approved plan, verifies the changes, and commits them when authorized.

The spec and plan live in `.vv/specs/` in your project. To switch agents after planning, give the next agent the path to `plan.xml` and ask it to use `vv-execute`. It can read the decisions and acceptance criteria without the original chat.

## Skills you can use on their own

| When you want to… | Use |
| --- | --- |
| Check whether a test can catch the bug you care about | [vv-verification](skills/vv-verification/SKILL.md) |
| Review a change against requirements without editing files | [vv-review](skills/vv-review/SKILL.md) |
| Design or audit an interface for visual consistency and accessibility | [vv-ui-design-principles](skills/vv-ui-design-principles/SKILL.md) |
| Edit docs, PR descriptions, or reports without changing their meaning | [vv-write-for-humans](skills/vv-write-for-humans/SKILL.md) |
| Write instructions another agent can follow and verify | [vv-write-for-agents](skills/vv-write-for-agents/SKILL.md) |
| Find where repository instructions have fallen behind the code | [vv-improve-context](skills/vv-improve-context/SKILL.md) |
| Turn a difficult session into a reusable lesson or runbook | [vv-reflect](skills/vv-reflect/SKILL.md) |
| Leave the next session a record of decisions and unfinished work | [vv-handoff](skills/vv-handoff/SKILL.md) |

[MIT License](LICENSE)
