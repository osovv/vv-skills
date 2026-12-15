# Worker handoff

Dispatch one dependency-ready task to one implementation worker by default. Assume a
fresh context. Supply the working directory, pinned starting state and:

- Task ID, component, outcome and full contract, preserving fenced code.
- Dependencies, affected consumers and a diagnostic scenario for the property at risk.
- Every criterion, applicable invariant and required check. Ask for the observed result
  against each criterion.
- Allowed files, restrictions and exclusions, including unrelated changes to preserve.
- Return status, changed files, evidence and unresolved concerns. If blocked or missing
  context, name the obstacle or decision needed and stop.
- Challenge a faulty premise in the assignment. Show the caller or counterexample,
  suggest a local alternative and flag any decision outside the worker's authority.

Let the worker finish its local edit, test and fix cycle. Read the actual changes and
evidence even on `DONE`. For `DONE_WITH_CONCERNS`, classify concerns against the contract;
an observation alone doesn't justify another pass. For a hard stop return to the owner
with the missing context, alternative approach or plan change needed.
