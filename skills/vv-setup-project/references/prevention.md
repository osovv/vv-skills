# Turn a review rule into a working check

Start with an observed failure or an agreed invariant. Write down one change to reject and a
similar valid one to keep. Choose a mechanism that can tell them apart.

Each row compares a proposed safeguard with a case that defeats a simpler rule.
For example, a shop rounds prices for display but must export exact amounts for accounting.

| Problem | Candidate protection | Counterexample to a naive rule |
|---|---|---|
| Multiple owners of display rounding | Export one money API; restrict direct currency formatting outside its owner where the language allows | A machine-readable export uses exact minor units, not presentation rounding |
| New cross-layer calls | Restrict package exports or check resolved imports, including aliases and re-exports | Tests may have a documented fixture boundary that production code cannot cross |
| Tenant context lost in a worker | Require context when constructing the repository; exercise the real queue and storage in isolation | A check that only looks for a tenant parameter can pass while the cached result is shared |
| A repeated error loses context | Provide one structured logging operation and check required fields at its boundary | A text search for `requestId` misses aliases and accepts the wrong value |

## Work through a rule

### Propose before changing anything

1. Identify the actual owner, allowed consumers and narrow exceptions. If two APIs compete,
   first resolve which is supported. If removing a bypass solves the problem, prefer that to
   teaching every agent about it.
2. Inspect the project's installed tooling. For syntax visible to a parser, try its native AST
   selector or lint extension, scoped to the right packages. Match resolved symbols if local
   aliases or shadowing matter. For behavior, target the real boundary. Don't confuse text
   similarity with shared semantics.
3. For a change-only rule, distinguish existing debt from new occurrences against the real base.
   An allowlist of entire files can hide new violations. Don't weaken a final-state requirement
   into "no new violations" without a policy decision.

### Validate the approved check

1. Make the diagnostic point to the supported alternative. Run a small fixture containing the
   violation, a valid use by the owner and a valid neighbor. For a dependency rule, test both
   direct and indirect imports. Check exit status and the reported reason. Restore only your
   temporary changes and confirm the normal project command still works.
2. Record what the check misses. A clone detector can miss a short semantic duplicate; an AST
   selector can detect a known bypass but not independently reimplemented arithmetic. Leave
   those judgment calls in review. Revisit after a missed defect, false alarm or contract change.
