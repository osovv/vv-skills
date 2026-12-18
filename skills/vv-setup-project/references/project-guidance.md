# Where project knowledge lives

Use the project's existing names and precedence. The table is a routing guide, not a list of
files to create. Propose changes at the maintained source and point readers there.

| Reader's question | Default home if needed | Keep out |
|---|---|---|
| Before acting, where do I start? | `AGENTS.md` or the existing host entry point | Full checklists for every subsystem |
| Who needs this product and why? | README introduction or product positioning | A feature inventory or rollout status |
| Which outcome wins when two user needs compete? | Product principles | Implementation details or unconfirmed priorities |
| Which terms must we distinguish? | Existing domain vocabulary or `GLOSSARY.md` | A dictionary of class names |
| How do we make engineering trade-offs here? | `CONTRIBUTING.md` or local engineering guidance | Restrictions that only applied to one task |
| Which local failures should a reviewer look for? | `REVIEW.md` or scoped review guidance | Generic review method, copied policies or command lists |
| How should I design a test or check a claim? | `VERIFICATION.md` or an existing check map | A transcript of the last run |
| Which visual decisions actually govern this UI? | Existing design system or `DESIGN.md` | Invented preferences, non-UI projects |
| Why can't this boundary be crossed? | Existing decision record, rarely `ARCHITECTURE.md` | Directory trees and implementation inventories |
| Which confirmed problems still exist? | `.vv/findings/` when the first record is authorized | Closed records, speculative observations and routine logs |

Don't create another entry point just because a different host uses another filename. Put a short
cross-cutting constraint where it reaches implementers before they choose an approach. Route
package-specific details to the narrowest reliable scope. If nested delivery is uncertain, provide
an explicit pointer from the root. Resolve conflicting instructions rather than layering on a third.

## What makes guidance useful?

Try the wording on the next change. A weak example may be true and still answer the wrong
question. The examples below assume the team has confirmed the preferred guidance.

| Purpose | Avoid | Prefer |
|---|---|---|
| Positioning: name the user and the problem | “Our app has offline maps, GPS and route export.” | “Trail crews need to find damaged sections and record repairs where there is no signal.” |
| Product principle: resolve a trade-off | “Show the conflict dialog when two edits overlap.” | “Preserve both edits, even if the author has to reconcile them later.” |
| Glossary: distinguish terms that change behavior | “A reservation is a booking record.” | “A *hold* blocks a seat until it expires. A *booking* guarantees the seat even after the hold deadline.” |
| Engineering preference: explain what should vary independently | “Every importer must subclass `BaseImporter`.” | “Keep file parsing separate from catalog rules so adding a format doesn't change which items qualify.” |
| Agent entry point: route the relevant task | “Read the release guide before every edit.” | “Before changing the public file format, check the compatibility examples in the release guide.” |
| Review: name a failure the reviewer can provoke | “Check for race conditions.” | “Can a late sync acknowledgement mark a newer local edit as synced?” |
| Verification: test the promise, not a private step | “Assert that the rename handler calls `save` once.” | “Rename a folder, reopen the workspace and find the original contents under the new name.” |

**Keep the decision, not just the example.** The product principle still helps when a
background sync has no dialog to show. The dialog itself belongs in the UI requirements.

**Don't turn a temporary limit into policy.** “Leave import out of this release” doesn't
mean “Never accept files.” Keep the exclusion with the release. If the lasting concern
is untrusted input, confirm the actual safety requirement before writing a standing rule.

**Don't fill in the missing decision.** Offline editing alone doesn't tell you whether
to keep both versions or let the last edit win. Show what each choice would lose and
ask about that difference. Once settled, use the agreed terms in examples, tests and
review questions. Link to the authoritative glossary rather than defining them again.

## Review policy

Start with what could go wrong for this product even after a rewrite. Check the risk
against actual contracts, callers and protections. In the sync example, a reviewer can
try two edits and delay the first response. Now try the control: with no second edit,
the same acknowledgement should mark the first edit as synced. A blanket ban on
processing late replies would break that case.

If a check already prevents the failure, keep only the judgment the reviewer still needs.
Don't turn current bugs into a permanent checklist.

For each project-specific rule identify **authority**, **scope or behavioral trigger**, **what
failure looks like**, **obligation** (mandatory or advisory), **exceptions** and **evidence**.
Say whether a mandatory rule protects the resulting state or forbids introducing a new violation.
Do not silently grandfather a safety invariant. An apparent exception needs an authorized source.

Use those distinctions to reason, not as required headings for every bullet. A question
directs attention; it doesn't make every answer a blocker. Show the actual violation or regression.
Link to the authority and checks where needed. If either is missing, record the gap.

Walk a root rule through a package change and a cross-cutting change outside the package. Local
guidance can add detail, not silently relax an applicable mandatory rule. Treat old examples as
evidence of practice, not authorization. Don't start a second policy just for VV.

## Verification guidance

Give test authors the team's approach to choosing boundaries and independent expectations,
including exceptions. Give reviewers a pointer to that same guidance. Separately, show how
to run the checks that exist today and what each result leaves open. A new method or changed
guarantee can require a map update; another example in an existing suite usually doesn't.

## Architecture and design

Prefer **no new architecture file**. Only propose a short boundary note if a durable, agreed
decision is repeatedly hard to infer and has no maintained home. State who owns the decision,
allowed dependency direction, why the boundary exists and what change should trigger a revisit.
Link to enforcement or a decision record. No classes, functions, file maps, current call chains,
roadmaps or lists of services to synchronize. If a reader can regenerate it from code, omit it.

For UI work, use the closest governing design decisions within the package, then project defaults.
If available, use `vv-ui-design-principles` for discovery. Only propose missing guidance based on
shipped or approved tokens, interaction decisions and constraints. Confirm with the owner before
writing; don't legitimize a deviation by changing the guide.
