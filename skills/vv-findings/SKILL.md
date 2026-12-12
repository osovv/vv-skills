---
name: vv-findings
description: Record, reconcile, group or close confirmed review and audit findings in a shared Git repository. Use for debt triage or a cleanup plan, not to review a PR or fix product code.
---

# Maintain unresolved findings

Keep a shared set of **current problems**, not a transcript, task tracker, policy document or
second Git history. Work from supplied findings or existing records. Listing, matching and triage
are read-only. Only the controller or a designated maintainer with authorization to update the
ledger writes records. Review and audit alone never grant it.

## Record

1. Check the current tree and relevant project decisions. Confirm the location, mechanism,
   consequence and evidence. Keep concrete, actionable debt that survives the delivery, not
   speculation, preferences, transient failures or blockers already fixed. Never defer a mandatory
   gate just by recording it. Don't infer that an unmerged change is on the default branch.
2. Search `.vv/findings/*.md` by rule, domain, symbol, aliases and mechanism, including moved
   code. Match the same underlying problem, not an identical line number or wording. If already
   known, reuse its ID. Update evidence or affected sites only for a material change. Group
   distinct occurrences of a class without treating one as permission for another.
3. When authorized, create one Markdown file per distinct problem in `.vv/findings/` on the
   relevant branch. Use `<short-slug>-<random-id>.md` with a fresh 12-hex suffix, check for
   collisions, never overwrite, and keep the ID stable across edits. No shared counter, generated
   index or archive. Check the path isn't ignored; never force-add or change ignore rules silently.
   If writes aren't authorized or possible, return proposed records marked **not saved**.

Example record (illustrative values, not defaults):

```markdown
---
id: RF-56cb0f4101d3
status: open
category: diagnostics
area: exports
origin: "PR #184, review F2"
---

# Export retries omit the attempt number

**Where:** `exports/worker.ts` → `retryExport`, warning branch.
**Evidence:** Two simulated timeouts produced identical warnings. The job still completed.
**Impact:** Operators cannot distinguish an initial attempt from a retry in these logs.
**Verify:** Repeat with one timeout and check the two warnings identify distinct attempts.
```

Use the real PR, task or reviewed revision as origin, not a future commit hash. Include an
applicable rule or related IDs when useful. Keep sensitive details, raw logs, secrets and personal
data out of Git. Use the project's private reporting route for sensitive issues.

## Reconcile

- Recheck records against the selected current revision, not just the original diff. A moved
  symbol, missing grep hit, quiet reviewer or absent test does not mean resolved. Keep an
  inconclusive record open and say what is missing.
- `open` means confirmed and outstanding. `deferred` requires an owner decision, reason and
  revisit condition in the body. Reassess when impact, reachability, policy or that condition
  changes. No record waives a new violation.
- To close, demonstrate the fix with the stated check, or obtain a documented rejection with
  the reason. With authorization **delete the active file**. Include ID, disposition and proof
  or reason in the change description and, when committing is authorized, the commit message.
  Git is the history: `git log -- .vv/findings/` and `git log -p -- <path>` recover it.
  A never-committed file has no history; report that case rather than claiming closure in Git.
- If the same failure returns, link its prior ID and reassess the new occurrence. Reconcile
  overlaps between parallel branches by mechanism, preserving origins, not by adding counters.

## Hand back

List known, new, changed, deferred, resolved, dismissed and unverified IDs as applicable. Group
remaining work into independently verifiable cleanup batches. For recurring patterns suggest
prevention at the source. Distinguish proposed edits, working-tree changes and changes actually
committed. Do not fix product code, commit or publish without separate authorization.
