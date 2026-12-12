# Where project knowledge lives

Use the project's existing names and precedence. The table is a routing guide, not a list of
files to create. Propose changes at the maintained source and point readers there.

| Reader's question | Default home if needed | Keep out |
|---|---|---|
| Before acting, where do I start? | `AGENTS.md` or the existing host entry point | Full checklists for every subsystem |
| Which local failures should a reviewer look for? | `REVIEW.md` or scoped review guidance | Generic review method, copied policies or command lists |
| How do I establish this property? | `VERIFICATION.md` or an existing check map | A transcript of the last run |
| Which visual decisions actually govern this UI? | Existing design system or `DESIGN.md` | Invented preferences, non-UI projects |
| Why can't this boundary be crossed? | Existing decision record, rarely `ARCHITECTURE.md` | Directory trees and implementation inventories |
| Which confirmed problems still exist? | `.vv/findings/` when the first record is authorized | Closed records, speculative observations and routine logs |

Don't create another entry point just because a different host uses another filename. Put a short
cross-cutting constraint where it reaches implementers before they choose an approach. Route
package-specific details to the narrowest reliable scope. If nested delivery is uncertain, provide
an explicit pointer from the root. Resolve conflicting instructions rather than layering on a third.

## Review policy

For each project-specific rule identify **authority**, **scope or behavioral trigger**, **what
failure looks like**, **obligation** (mandatory or advisory), **exceptions** and **evidence**.
Say whether a mandatory rule protects the resulting state or forbids introducing a new violation.
Do not silently grandfather a safety invariant. An apparent exception needs an authorized source.

Example only. Confirm the contract and replace the illustrative references with actual project
sources before adopting it. If a source or check is missing, record the gap instead of citing it.

```markdown
## Tenant isolation — mandatory final-state invariant

Apply to tenant-owned reads, writes, shared caches, exports and jobs. Trace identity across
boundaries even when the change is outside the data package. Another tenant's data must never
be returned or modified. See the tenancy contract for the authorized administrative path.
Evidence: VERIFICATION.md → Tenant isolation. If unavailable, report the missing proof.

## Query layout — advisory

For new selectors follow the data guide's naming examples. Don't block for spelling alone.
Bypassing the repository boundary is governed by the separate mandatory dependency rule.
```

Walk a root rule through a package change and a cross-cutting change outside the package. Local
guidance can add detail, not silently relax an applicable mandatory rule. Treat old examples as
evidence of practice, not authorization. Don't start a second policy just for VV.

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
