---
name: vv-findings
description: Use to triage confirmed review or audit findings, plan cleanup or reconcile a shared Git findings ledger. Record or close entries only when authorized. Not a fresh review or a request to fix product code.
---

# Maintain unresolved findings

Keep confirmed, unresolved problems in `.vv/findings/`. Identify the target branch and revision
before matching supplied findings or existing records. An unmerged change is not on the default
branch just because a review mentions it.

- **List, match or triage:** inspect and report only. Return proposed edits as **not saved**.
- **Record, defer or close:** only the controller or a designated maintainer with ledger write
  permission may apply the requested changes. Review and audit alone never grant permission.
  If a write is not authorized or possible, report the proposed change as **not saved**.

## Match before creating a record

1. Check the current tree and relevant project decisions. Confirm the location, mechanism,
   consequence and evidence. Keep concrete, actionable debt that survives the delivery, not
   speculation, preferences, transient failures or blockers already fixed. Never defer a mandatory
   gate just by recording it.
2. Search `.vv/findings/*.md` by rule, domain, symbol, aliases and mechanism, including moved
   code. Match the same underlying problem, not an identical line number or wording. If already
   known, reuse its ID. Only a material change warrants updating evidence or affected sites.
   Group distinct occurrences of a class without treating one as permission for another.
3. For each new problem, use one `<short-slug>-<suffix>.md` file. Generate 12 random hex digits
   and use **the same suffix** in `RF-<suffix>`. Check both path and ID for collisions. Keep the
   ID stable; a report-local ID such as `F2` belongs in `origin`, not `id`. No shared counter,
   generated index or archive.
4. Before creating the file, check that Git doesn't ignore the path. If ignored, report it as
   **not saved**. Never overwrite an existing record, force-add a file or silently change ignore rules.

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

- Recheck records against the selected revision, not just the original diff. A moved symbol,
  missing grep hit, quiet reviewer or absent test does not mean resolved. If inconclusive,
  preserve the record and its status and say what is missing.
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
prevention at the source and a check for the next occurrence. Label a suspected cause
as such. Distinguish proposed edits, working-tree changes and changes actually
committed. Do not fix product code, commit or publish without separate authorization.
