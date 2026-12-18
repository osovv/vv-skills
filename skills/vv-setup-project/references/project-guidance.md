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

## From an owner decision to guidance

Suppose a team builds a notebook for field researchers who lose connectivity. They would
rather resolve a conflict later than lose an observation. The following answers belong
to different readers, even if one short README holds all of them:

- **Positioning:** Field researchers need to record observations where they happen, even
  without a network connection.
- **Product principle:** Preserve both edits when choosing a winner would discard fieldwork.
  A conflict the researcher can resolve is preferable to silent loss.
- **Vocabulary:** A *saved* observation survives a local restart. A *synced* observation
  has also reached the shared notebook. A reader who confuses them might erase the only copy.
- **Engineering preference:** Keep conflict resolution independent of transport so importing
  a file and reconnecting to the network can use the same rule.

These are illustrative decisions, not defaults. The principle also helps decide what to do
when restoring a backup. It doesn't mandate a particular database or promise that recovery
already works. If the owner only specified offline capture, propose the conflict policy
as an open choice rather than inferring it.

Keep a term when confusing it with another changes behavior. Use the agreed words in
examples, tests and review questions. If the team already has an authoritative glossary,
link to it. Don't maintain a second definition.

## Review policy

Start with what could go wrong for this product even after a rewrite. Check the risk
against actual contracts, callers and protections. Write the shortest prompt that directs
attention to the failure. For the notebook: “Can a late sync acknowledgement mark a newer
local edit as synced?” A reviewer can try two edits and delay the first response.
“Check for races” gives no such lead.

Try a legitimate neighboring change. An explicit discard is different from silent loss.
Avoid forbidding both. If a check already prevents the failure, keep only the judgment
the reviewer still needs. Don't turn current bugs into a permanent checklist.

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
