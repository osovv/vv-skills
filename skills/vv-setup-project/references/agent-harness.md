# Design a harness around a real task

A harness is how a contributor can operate and investigate the product. It might be
one existing command. Start with a task that currently needs the author's help, not a
list of tools to install. During discovery trace the path without running the system.
Build and exercise only what the approved setup covers.

## Find the missing step

Take a recent bug or representative change. Starting with the intended checkout and
documented prerequisites, walk it as a new agent:

1. Can I identify or start the right instance and prepare a repeatable input?
2. Can I perform the operation through a supported consumer, with the right role?
3. Can I tell what happened, including delayed effects? If it fails, can I distinguish
   an invalid input, a missing dependency and a product defect?
4. Can I repeat the experiment, including after interruption, without affecting others?

For each real gap name the blocked decision and the missing capability. “Cannot tell
which export failed” is actionable. “No tracing platform” alone isn't. A library may
need only a small consumer and a reproducible fixture.

## Choose the smallest durable intervention

| What the contributor had to do | First option to investigate |
|---|---|
| Rediscover a working command | Link it at the point where someone would look for the operation |
| Recreate a particular state | Reuse a fixture factory or add a scoped, repeatable seed |
| Coordinate several processes manually | Extend the existing runner with readiness and a way to inspect or stop the run |
| Repeatedly combine responses to answer one question | Offer a narrow command over supported interfaces, with structured results and useful failures |
| Guess a decision hidden inside the product | Check existing diagnostics first. If insufficient, propose an observable outcome at the decision owner |

Prefer the project's normal interfaces. A driver can arrange inputs, submit work, wait
for completion and read back results. Keep business decisions and authorization in the
product. A driver that calculates its own approximation of the result doesn't exercise
the application. A direct database seed may arrange a prerequisite but cannot stand in
for a creation flow under test.

## Hand off a working path

Reuse the existing place for commands and fixtures. Give the next agent the starting
conditions, entry point, target selection, success signal, diagnostic route and cleanup.
For long operations provide a way to recover status rather than resubmitting blindly.
Keep machine-readable output bounded; distinguish empty, partial and failed reads.

Replay from the promised starting state without relying on an open shell, cached login
or untracked helper unless it's an explicit prerequisite. For team setup check that
required assets are tracked or provisioned, including generated inputs. Distinguish
“worked here” from “reproduced in a clean checkout”. If only part was exercised, name
the last observed step and what remains unproven.
