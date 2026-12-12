# What does the reader have to know at once?

Start with a question a maintainer must answer, such as “can a cancelled delivery be
dispatched?” Follow the real path until you can answer. Note where you had to leave it to find
a rule, reconstruct earlier state, or remember a hidden precondition.

## Separate the costs

- **Required by the problem:** a carrier cutoff, a contract with an older client, two writers
  that can race. A shorter implementation that ignores one of these is not simpler.
- **Introduced by the solution:** five representations of the cutoff, a callback that must run
  first, a boolean that must be reset on every return. Try removing one of these obligations.
- **Cost of finding the answer:** which names, examples and implicit transitions must a reader
  discover? A familiar framework can feel easy while hiding a difficult ordering constraint.
  An unfamiliar but explicit query can have the opposite trade-off.

## Simulate a change

Suppose the cutoff moves from booking time to pickup time. Trace where each candidate design
would need an edit, what could silently disagree and which checks would detect it. Then try
changing only the text shown to the customer. That should not alter the dispatch policy.

Compare the two paths by the decisions that must be coordinated, not by a score for lines,
arguments, files or classes. A single procedure can make the order of work obvious while
exporting a policy to several callers. A dozen well-named steps can still leave readers
reconstructing that order across a dozen files.

**Keep the procedure** if a reader can explain the result, failure and next change from the
local flow. **Decompose** if a named operation hides something that the reader could then
forget: a difficult calculation, volatile representation, safety condition or protocol. Name
that detail and show the caller before and after. If both versions require the same knowledge,
prefer the more direct one.
