---
name: vv-dossier
description: Present the outcome of work with evidence for a human reader. Use for a dossier, delivery demo, before/after report or retrospective on a task, PR, feature or release by anyone. Not a routine completion message, a review or an acceptance decision.
---

# Show what the work delivered

What changed for the reader? How do we know? Do they need to act? For a self-contained
chat request, answer from the supplied facts in one short paragraph. No workspace survey.
For an explanation of an idea rather than a delivery, use `vv-show-me` if available.

## Establish the result

- **Before work starts**, arrange any baseline or recording that would be lost after edits.
  For planning only, give the capture plan and stop.
- **Afterwards**, compare the requested versions, not the nearest checkout. Clarify an
  ambiguous target. For several PRs, report the net effect after corrections and reverts.
  Distinguish merged, deployed, enabled and observed. A finding omitted from a later
  review isn't necessarily fixed.
- Open cited evidence. Match it to the revision, scenario and environment. Report only
  what it shows: an acknowledgement proves what the interface displayed, not a change
  in storage. Label inferences and secondhand reports. Never invent a baseline or reuse
  stale evidence. Missing proof is a gap, not a defect.

Choose the strongest evidence of the behavior, not a format based on changed paths.
For analysis, present the findings and limits. For capture or difficult comparisons, see
[choosing evidence](references/evidence.md). Propose the smallest missing check; run it
only when authorized, using `vv-verify` or an equivalent procedure.

## Present it

Lead with the outcome or blocker. Put the key contrast next to its proof. Compress routine
successes; separate failures from untested claims and say why. Show current risks, pending
approvals and the action needed. Link the deliverable; leave logs and chronology in details.

Follow the requested medium and applicable personal or project instructions, including
named templates. Don't probe for extra configuration. Resolve conflicts affecting obligations
or disclosure. Apply `vv-write-for-humans` to prose and captions; load it if available and
not already in context. Preserve attribution, conditions, uncertainty, quotes, units and values.

For HTML use `vv-ui-design-principles` if available. Check links, media, keyboard access
and narrow layouts as permitted. Return the location if saved and state material gaps.

Use only authorized destinations. Redact sensitive details, including in attachments, and
escape untrusted content. Preserve actual verdicts. Reporting alone never authorizes fixes,
acceptance, deployment, publication or merge.
