# Design notes and influences

These are reading notes, not additional instructions or required dependencies. The choices in
this skill are VV's synthesis. The sources don't all recommend the same designs.

## What should stay together?

- Fred Brooks, [No Silver Bullet](https://www.cs.unc.edu/techreports/86-020.pdf), distinguishes
  the difficulty of specifying a complex system from difficulties in its representation.
  Ben Moseley and Peter Marks, [Out of the Tar Pit](https://curtclifton.net/papers/MoseleyMarks06a.pdf),
  §§4, 6–7, push further on unnecessary state and control. We keep required sequences visible
  in procedures, but question ordering that exists only to synchronize redundant state.
- David Parnas, [On the Criteria To Be Used in Decomposing Systems into Modules](https://wstomv.win.tue.nl/edu/2ip30/references/criteria_for_modularization.pdf),
  contrasts dividing a system by processing steps with hiding design decisions. Steve McConnell's
  *Code Complete* (2nd ed., chapters 5 and 7), [information hiding](https://stevemcconnell.com/wp-content/uploads/2017/08/MIAInformationHiding.pdf)
  and [reasons for a routine](https://stevemcconnell.com/articles/why-you-should-use-routines-routinely/)
  inform the question “what can the reader now forget?” A visible business sequence doesn't
  require a module per step.
- John Ousterhout, [A Philosophy of Software Design](https://web.stanford.edu/~ouster/cgi-bin/book.php),
  and Matt Pocock's [codebase design](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/codebase-design/SKILL.md)
  inform the caller comparison and removal experiment. We compare nearby alternatives without
  requiring a particular vocabulary, interface count or panel of agents.

## Which similarities matter?

- Eric Evans's *Domain-Driven Design* and Martin Fowler's [bounded context example](https://martinfowler.com/bliki/BoundedContext.html)
  explain why common vocabulary can mask different models. Scott Wlaschin's
  [Domain Modeling Made Functional](https://fsharpforfunandprofit.com/ddd/) and
  [contact example](https://fsharpforfunandprofit.com/posts/designing-with-types-making-illegal-states-unrepresentable/)
  motivate testing the legal combinations before picking a representation.
- Sandi Metz, [The Wrong Abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction),
  cautions against merging unrelated rules. This doesn't excuse duplicating a compatible
  existing owner. Fowler's [Extract Function](https://refactoring.com/catalog/extractFunction.html)
  and [Inline Function](https://refactoring.com/catalog/inlineFunction.html) make the two
  directions of simplification concrete.

## Where should computation and effects live?

- Rich Hickey's [Simple Made Easy](https://www.infoq.com/presentations/Simple-Made-Easy/),
  Clojure's [state model](https://clojure.org/about/state) and
  [transients](https://clojure.org/reference/transients) distinguish entanglement, changing
  identities and private construction. The transferable test is who can observe a write,
  not whether every language should imitate Clojure collections.
- Gary Bernhardt's [Boundaries](https://www.destroyallsoftware.com/talks/boundaries),
  Tim Riley's [functional command objects](https://www.icelab.com.au/notes/functional-command-objects-in-ruby),
  [Hanami components](https://hanakai.org/learn/hanami/v2.2/app/container-and-components)
  and [Dry Operation](https://dry-rb.org/gems/dry-operation/main/) illustrate explicit values,
  dependencies and failure paths. A failure result after an effect doesn't imply rollback.
- Fowler's [Transaction Script](https://martinfowler.com/eaaCatalog/transactionScript.html),
  [Domain Model](https://martinfowler.com/eaaCatalog/domainModel.html) and
  [Domain Logic and SQL](https://martinfowler.com/articles/dblogic.html) offer different places
  for rules. [ROM](https://hanakai.org/rom) and Drizzle's [queries](https://orm.drizzle.team/docs/select)
  and [transactions](https://orm.drizzle.team/docs/transactions) illustrate explicit data access,
  not a mandate to replace the host project's persistence layer.
- Angular's [effect guidance](https://angular.dev/guide/signals/effect) illustrates the difference
  between a derived value and synchronizing an external system. Scheduling is framework-specific.
- Lauren Tan's pstack principles on [reader load](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-minimize-reader-load/SKILL.md)
  and [structural prevention](https://github.com/cursor/plugins/blob/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)
  inform the search and prevention exercises. Whether they improve agent choices in a particular
  repository is a behavioral question, not a result established by these sources.
