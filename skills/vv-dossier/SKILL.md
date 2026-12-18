---
name: vv-dossier
description: Use for a delivery demo, dossier or before/after report on a task, PR, feature or release by anyone. Plan baseline capture before edits if needed. Show human readers what changed and the evidence. Not a routine update, review or acceptance decision.
---

# Show what the work delivered

What changed, how do we know, and who needs to act? For a self-contained chat request,
answer from supplied facts in one paragraph. No workspace survey. For ideas rather than
deliveries, use `vv-show-me` if available.

For source in chat, return text only. A filename or size target doesn't authorize
writing a file, even temporarily. If measuring or rendering would require a prohibited
tool, stay within the allowed tools and report the unchecked limit.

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

Choose proof by behavior, not file path. For analysis show findings and limits.
Read [choosing evidence](references/evidence.md) for capture or difficult comparisons,
not summaries of supplied facts. Propose the smallest missing check; run it only when
authorized, using `vv-verify` or equivalent.

## Present it

Lead with the outcome or blocker. For a new capability, show what the intended user
can now do and where they still need help. Put the key contrast next to its proof.
Compress routine successes; separate failures from untested claims and say why.
Show current risks, pending approvals and the action needed. Link the deliverable;
leave logs and chronology in details.

Follow the requested medium, personal and project instructions and named templates. Don't
probe for configuration. Resolve conflicts affecting obligations or disclosure. Apply
`vv-write-for-humans` to captions and prose: preserve attribution, conditions, uncertainty,
quotes, units and values. Load it if available for full reports, not short updates.

For HTML, protect literal evidence even in headings (`code, pre { white-space: pre-wrap;
text-transform: none; overflow-wrap: anywhere }`). Confine wide tables to a scrollable
region. Its grid or flex ancestors must also shrink (`min-width: 0`). At 375px check
the document width, not just the table. Check displayed values, keyboard access, links
and media as permitted. Consult `vv-ui-design-principles` for product UI or audits if
available. Give the location and distinguish checks of the report itself from checks of
the product. If the page wasn't opened, say so, even in a source-only reply.

Use only authorized destinations. Redact sensitive details, including in attachments, and
escape untrusted content. Preserve actual verdicts. Reporting alone never authorizes fixes,
acceptance, deployment, publication or merge.
