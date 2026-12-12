---
name: vv-dossier
description: Present the outcome of work with evidence for a human reader. Use for a dossier, delivery demo, before/after report or retrospective on a task, PR, feature or release by anyone. Not a routine completion message, a review or an acceptance decision.
---

# Show what the work delivered

Help the reader decide what changed, how we know and whether they need to act. Report the
result they can observe, not a diary of the work. For a visual explanation of an idea without
a delivery to assess, use `vv-show-me` if available.

## Establish the comparison

1. Identify the reader, original request, scope, baseline and result. Resolve the requested
   versions, including working edits or deployed builds when relevant. Don't substitute the
   current checkout for the requested result. If the target is ambiguous, ask; if the baseline
   is gone, show what is known now and mark the comparison unavailable.
2. Follow the requested format and applicable personal and project guidance already in context.
   Use a named template or evidence procedure when supplied. No config search, setup, sibling
   skill, dedicated writer or specific tool is required. Resolve conflicts that affect obligations
   or disclosure. A preference for brevity cannot waive a required check.
3. Match the timing:
   - **Requested with the work:** before changing the starting state, identify what can't
     be recovered later. Arrange the baseline, scenario and captures with whoever implements
     and verifies. Collect once; write the report from the final result, not on every retry.
   - **Requested afterwards:** inspect the actual delivery and available records, whoever
     produced them. For several PRs, trace the combined result, including reverts and later
     corrections. Don't add up claims from individual PR descriptions.

## Select the proof

Open the evidence you cite. Match it to the claim, version, environment and scenario. Separate
observations from author reports, static inferences and missing evidence. If new checks are
needed, propose the smallest one or use `vv-verify` or an equivalent procedure when authorized.
Never fabricate a baseline, screenshot, command output or successful step.

Choose by observable effect, not file extension. Pair equivalent states for a visual change;
show ordered steps for a journey; compare the same input and resulting state for an API or CLI.
Combine views when an interaction crosses boundaries. For analysis work, present the actual
findings, sources and limitations instead of inventing a code change.

Use [choosing evidence](references/evidence.md) for capture, comparison and stale results,
or [worked examples](references/examples.md) for mixed and retrospective deliveries.

## Write for the reader

Apply `vv-write-for-humans` to the summary, captions and action text. Load it if available
and not already in context. Even alone, preserve conditions, attribution, exact values,
units, quotes and uncertainty. Compare each headline and caption with its evidence.

Aim for one screen before supporting detail. For a small result in chat, a contrast, a
qualification and the next decision can fit in three sentences. State each fact once.
Keep a predictable reading order without forcing a template:

- **Outcome first.** What can the reader do now, or what stopped the work? Put the most
  important contrasts and their evidence together. Lead with the net effect, not file names.
- **Confidence.** Compress routine successes. Separate failed checks from what wasn't
  checked and why. Keep limitations beside the affected claim. Don't present resolved findings
  as current, or a quiet re-review as proof that an earlier issue was fixed.
- **Decision.** Surface remaining risks and any action the reader must take, including an
  outstanding approval even if tests pass. Link the deliverable and supporting material.
  Move logs, file lists and chronology behind links or disclosure, not the decision itself.

## Deliver within scope

Honor the medium: a compact reply, a tracker-ready note or a durable artifact. For HTML apply
`vv-ui-design-principles` if available. Keep essential text visible, comparisons accessible,
and controls usable by keyboard and on narrow screens. Check links, media and interactions
from the reader's destination; state what couldn't be checked. Return the location if saved.

Use only authorized destinations and audience-safe material, including attachments and hidden
content. Redact sensitive details explicitly, escape untrusted text and omit inaccessible
private links. The report request alone doesn't authorize changing the product, running a
deployment, publishing, merging or accepting work. Preserve existing verdicts and distinguish
them from your description. A missing demonstration is a gap, not evidence of a defect.
