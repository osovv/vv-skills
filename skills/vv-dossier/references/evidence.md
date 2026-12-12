# Choosing evidence

Start with the sentence the reader might reasonably doubt. What observation would look
different if that sentence were false? If both the broken and the working version would
produce this artifact, it doesn't establish the claim.

## Before the work

Agree on the observable result and any requested demonstration early. An extra demonstration
can be waived without waiving verification. Name the scenario, starting data, baseline,
candidate and relevant settings. Keep the original capture separate from later attempts.
Use safe fixtures. If a required capture is unavailable, flag that while the reader still
has a choice. Don't silently substitute an illustration for a requested recording.

## Match the question

| What the reader needs to see | Useful evidence | What it doesn't establish |
|---|---|---|
| A control moved | Same screen, state, data, theme and viewport on both versions | Saving still works |
| A screen matches a design | Reference and capture of the same state at matching dimensions, deviations marked | A previous build looked like the reference |
| A multi-step feature works | Ordered frames with action and visible outcome per step; include a failed step where it stopped | Timing or smooth motion between frames |
| Timing or motion matters | Real playback with a label for the scenario and relevant timestamps | A captioned slideshow is not a recording of the run |
| An API or command changed | Sanitized input, response or stdout, status or exit code, and the resulting state | A success status alone doesn't prove persistence |
| A bug was fixed | Same reproduction fails for the expected reason on the base, passes on the result; a valid neighbor still works | The entire class of failures is gone |
| A migration is reversible | Data checks before and after plus an observed rollback on a safe copy | A down script alone proves only that a script exists |
| A change is faster | Comparable workload, hardware, sample size, distribution and measurement window | One fast run doesn't establish a trend |

## After the work

- Trace the requested revision or release to its actual artifacts. Mark a later replay as
  a replay; it cannot establish what happened during the original deployment. An earlier
  screenshot is historical until its relevance to the current build is established.
- For a group of changes, distinguish merged, deployed, enabled and observed. Show the
  combined behavior for the relevant audience. Attribute individual changes only when the
  history supports it.
- If the task spans UI and storage, combine a small visual comparison with the saved value
  on reload. A changed label may need only a pair, not a video. A refactor might need a
  structural diff and a check of preserved behavior, not an image at all.
- Put evidence identifiers or readable links near their claims. Check that attachments are
  present, playable and safe for this audience. A trace can include private inputs even if
  its thumbnail looks harmless. Prefer a labeled sanitized extract to sharing raw logs.
