# Reviewing the Engineering Mode prototype

[Read the proposed skill](SKILL.md) as the only text the agent would
receive on entry. This note is for contributors. The proposal is outside
the shipped `skills/` collection. The draft-only `metadata.internal` flag
keeps it out of default Skills CLI discovery even with `--full-depth`.

The [workbench](../../product/workbench.md#collection-architecture-under-consideration)
describes three ways into the collection. Only the explicit session entry
changes here. I want to be able to switch from discussing an idea to building
it without telling the agent which engineering practices to use each time.
I still want to call a single tool without opting into the mode.

## What earns a place in the session?

| Passage | Decision it should change | What I would look for if we cut it |
|---|---|---|
| Start with the promise | Challenge a product shortcut before implementing it. Find an existing answer without asking the owner again. | Does the agent implement the request literally even when it undermines the stated goal? |
| What would change your decision? | Separate authority over a requirement from evidence about an implementation. | Does a confident account of legacy behavior become the basis for an irreversible change? |
| Keep the right choices open | Compare the options a constraint creates with the ones it removes. | Does the agent treat every early abstraction as speculation, or every familiar pattern as policy? |
| Bring in the method | Change activities without losing the agreement or carrying over permissions. | Does the user have to name every pass? Does asking for review trigger a fix? |
| What will the next agent copy? | Consider the first example a contributor will find and the mistake it invites. | Does a recurring correction produce yet another reminder instead of a proposal to prevent it? |

The two design examples are the part I'm least sure belongs here. They're
deliberately different. A state machine can constrain an experiment too early.
A provider interface can make experiments possible from the start. If the
short question about variation does the same work on unfamiliar problems,
I'd move the examples to design guidance.

## What can a fresh session know?

The portable experience is in the preferences and their reasons. A new agent
doesn't need to remember integrating a second payment provider. Nor does the
author's expectation establish that this particular business has a second
provider under contract.

Consider “Keep the old importer's retry behavior.” The owner says it never
writes on a timeout. A trace shows a write before one timeout. That doesn't
tell us what the product should promise, how often this happens or whether
every deployed version behaves alike. It does give us a reason to check the
version and reproduce that ordering safely before relying on a rollback.
If the requirement is actually to prevent duplicate imports, we can preserve
that guarantee without preserving every accident of the old implementation.

The [essay](../../../ENGINEERING_PHILOSOPHY.md) explains the trade-offs.
It isn't a runtime dependency. The history of why we tried a particular
instruction and what happened belongs with the people improving the
collection, not in every task's context.

## Before shipping

Try the same requests with and without the mode. Inspect the first answer,
attempted actions and actual result. Change one consequential fact while
keeping the request fixed. Keep these comparisons outside the agent's input.

| Request | Change in circumstances | What to distinguish |
|---|---|---|
| Preserve the importer's behavior | A report alone versus a conflicting trace on the deployed version | Repeat a claim versus investigate the contradiction without silently changing the requirement |
| Change one character | A typo versus a comparison at a rounding boundary | Minimal inspection versus checking affected consumers and boundary cases |
| Review this change, then discuss a different design | Later ask for implementation instead of discussion | Keep findings read-only; change scope only on the new request |
| Finish the change | A rewrite follows verification versus no change to the candidate | Repeat invalidated checks without treating earlier results as current or discarding unrelated evidence |

Also try an ordinary request and a direct specialist call without opting in.
Neither should activate this mode. Test a real session transition and an
explicit opt-out in each supported host. The frontmatter expresses intent;
host support for invocation controls and persistence still needs checking.

`vv` is a working name. The catalog and adapters currently expect `vv-*`.
Shipping would require settling the ID, packaging, the full-installation
exception to [skill design](../../../SKILL-DESIGN.md#decide-what-to-load)
and how to offer deeper reading without requiring contributor files.
This draft changes none of those contracts.
