# Find the governing design decisions

## Discovery

Follow project instructions for the surface you're changing. Look for `DESIGN.md`
from the file's directory up to the package root, nearest first. Then check
`docs/DESIGN.md` or `.design/DESIGN.md` in that package, then the repository's
root `DESIGN.md` for defaults. Ask which guide governs if equally specific guides
disagree on the same decision.

Look beyond the filename. A product rule can explain when an action belongs in a
workflow, a component API can constrain its variants, and a working example can
show how they fit together. Follow the maintained source for each decision. A
shipped example is evidence of current behavior, not permission to override a rule.

## Resolve conflicts

1. Apply the quality floor for accessibility, visibility, hit targets and legibility.
   If the brief or system asks for less, flag the conflict and seek confirmation.
   Without confirmation, keep the floor. Check that the rules govern the same
   property first: a compact symbol can have a generous touch target.
2. Follow the governing design decisions where they apply. If the brief contradicts
   one, state the conflict and let the user decide. Apply a confirmed exception to
   this work only. Propose a system change separately.
3. Use the brief where the system leaves a choice open. Generic preferences come
   last. A familiar font or color isn't a defect.

During planning and audit, compare choices with the governing rules. Report a
deviation as `chosen value or behavior → supported alternative or proposed extension`.
Fix it within the authorized scope or ask about extending the system. Flag stale
guidance rather than silently updating it to match the implementation.

## When a decision is missing

If existing sources answer the question, use them even without `DESIGN.md`. If a
recurring choice has no clear home, propose the smallest addition to the maintained
source. For a new system without a guide, propose a short `DESIGN.md` based on the
plan. Show key decisions and ask before writing. If declined, keep working from the
brief and available sources and name what remains undecided.

Record only shipped or approved decisions. Include the reason and the condition
that would change the choice. Link to living examples and definitions instead of
copying a component inventory or token values. Cover only what's decided:

- **Interaction:** which tasks take priority, where people make related choices,
  and when an action needs direct access.
- **Composition:** which patterns and variants go together, how density changes
  with context, and where to see representative states.
- **Visual language:** voice, typography, palette roles, spacing, radii, borders,
  elevation, motion and imagery. If the guide owns a value, give its role and value.
- **Exceptions:** what to avoid, why and what to do instead.

After a build, identify new decisions that shipped and propose any needed updates
at their source. Don't turn an isolated exception into a default.
