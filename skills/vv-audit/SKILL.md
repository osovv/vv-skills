---
name: vv-audit
description: Investigate an existing domain, system or codebase for defects, architectural drift and recurring failures across changes. Use for broad or adversarial audits. Report evidence without edits. For findings attributable to one change use vv-review.
---

# Audit a system

Find failures that reviewing one delivery in isolation can miss. The unit is a system, boundary,
domain or property, not necessarily a time window. Existing defects count. This is a read-only
investigation, not a merge gate. Don't edit the project, register findings, open tasks or fix code.

## Frame the investigation

1. State the question and pin the snapshot, included surfaces, critical properties and exclusions.
   If the requested snapshot is unavailable, name the gap instead of substituting the checkout.
   For a whole repository, map the independently testable areas, not just recent changes.
2. Read applicable project and package instructions, `REVIEW.md` or its equivalent, domain
   contracts, data boundaries and any verification map. Distinguish adopted policy from examples,
   migration states and accidental precedent. Trace cross-cutting rules across packages.
3. Use history when requested or when it can answer the question. For an evolution audit, pin
   the range, identify actual deliveries and compare their assumptions with the integrated result.
   Do not equate commits with PRs, or a cumulative diff with their interactions.

## Try to falsify the important claims

Choose probes by consequence. Use one investigator by default. With explicit authorization
and a finite budget, split only areas that can be examined independently. Keep a cross-boundary
failure path with one investigator. Supply the snapshot, assigned area, relevant contracts,
read-only limits and evidence requirements. No recursive delegation.

- **Trace a user or data path end to end.** What fact must hold for this design to be safe?
  Follow identity, representation, storage, caches, background work and returned results. Test a
  counterexample where the fact could stop holding. For tenant isolation, for example, use
  approved synthetic tenants with a colliding local ID, warm a cache and check the other
  tenant's result and persistent state. Don't infer isolation from a single successful request.
- **Combine operations.** Interleave retries, cancellation, partial failure, concurrent updates,
  configuration changes and version skew where relevant. A cache, a new writer and a worker can
  each be correct in isolation while the combined path serves stale values. Trace actual ordering.
- **Find competing decisions.** Which modules implement the same policy? If it changed tomorrow,
  which independent sites would have to agree? Check diverging defaults, bypasses, ownership
  cycles and obsolete examples a future contributor could copy. Try the opposite
  change too: can two independent rules still evolve separately?
- **Simulate a change.** Trace one real operation and a close variation. Identify knowledge
  scattered across callers, writable copies that can drift and effects whose ordering is
  implicit. Compare keeping, removing or adding a boundary. Use `vv-codebase-design` if
  available. Report concrete costs or failures, not departures from a preferred paradigm.
- **Challenge the checks.** Which plausible failure would still leave CI green? Examine what the
  tests actually observe. Look for an independent oracle or a known failing case.

Use permitted, non-mutating experiments on the real surface. Don't run unsafe probes or copy
private data. For each candidate try to disprove it: find the guard, consumer, exception or control
case. Reproduce behavioral failures when possible and report the command, expected and actual
result. Label static demonstrations separately and keep untested hypotheses out of confirmed bugs.
On deep passes, check for uncovered boundaries once after the first findings, not until "clean".

## Synthesize

- Compare against relevant `.vv/findings/` entries **after** investigation. Link unchanged IDs;
  flag changed impact, new occurrences or evidence of resolution. Never suppress a distinct
  failure merely because the same class is known.
- Group occurrences by mechanism, then look for patterns across groups. Prefer one preventive
  change at the owner (API, type, boundary rule, test or guidance) to many identical fixes.

## Report

Name the snapshot and account for each area: examined, partly examined or skipped, with limits.
Rank confirmed findings by consequence and cite the location and evidence. Separate assumptions
checked and cleared from unproven risks with a next probe. If none were confirmed, say so within
that coverage. Propose small independent batches with a verification target for each, without a
quota. Offer registration separately (`vv-findings` if available).
