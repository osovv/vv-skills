# Today's code is tomorrow's example

I'm willing to do a lot of engineering so I can write very little
application code. Then I want the freedom to write that code in the
most ordinary way imaginable.

I like sophisticated type systems and straightforward procedures. I
admire functional programming and have no objection to a mutable variable
in a loop. I think Rails is an excellent product and Active Record is a
poor way to model a business. I want fewer unit tests and considerably
more verification.

Most of my engineering preferences took shape long before I started
working with coding agents.

What changed is how often I have to live with engineering decisions
I didn't make myself.

When I wrote the code myself, I made hundreds of small decisions as
I went along. These days, agents almost always make those decisions
for me.

Even when I write the spec myself, I make very few of those decisions.
Most never make it into the spec. Many will never receive individual
human review. And each of them changes the environment in which the
next decision will be made.

Chapters I through V describe how I designed, wrote and tested software
before I worked with agents, and why I did it that way.

Chapter VI describes what changed when agents started writing the code
for me. I explain the judgment I want them to exercise and why I still
care how the code is written even when I don't read it myself.

In the epilogue, I explain why I built VV Skills and what I want
agents to learn from them so I don't have to start from scratch
every time I open a new session.

## I. What programming is

When I look at a program, I see data structures, transformations of those
structures and interactions with the outside world. I don't see a
collection of objects looking for responsibilities.

I could hardly improve on the title *Algorithms + Data Structures = Programs*.
What I like about that formulation is how much freedom it leaves me.
I can add an operation without having to find an object to hang it on.
I can use the same few representations for a surprising number of things.

Alan Perlis put it beautifully in *Epigrams on Programming*, number 9:

> It is better to have 100 functions operate on one data structure than
> 10 functions on 10 data structures.

Alexander Stepanov's work on generic programming makes me ask the
reverse question: how many different kinds of data can I use the same
algorithm on? Finding the cheapest flight and finding the shortest
song are both searches for a minimum. In one case I compare prices,
in the other I compare durations. That's all the algorithm needs from
me. A flight and a song don't need a common base class.

### An engineering education

You may think you've learned four programming languages because you've
written code in JavaScript, Java, Python and C#. You write essentially
the same C-style imperative program in all four. As far as I'm concerned,
you've learned the same way of programming four times.

I consider that an incomplete engineering education. I think every software
engineer should be familiar with
[*Structure and Interpretation of Computer Programs*](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book.html).
I want engineers to build enough of a language themselves to see how
their design choices shape the programs they can write in it.
What are the primitive operations? How do you combine
them? Can you give the result a name and use it wherever you could use a
primitive? I ask those questions about application libraries all the time.

I love the premise of *Seven Languages in Seven Weeks* and its sequel,
[*Seven More Languages in Seven Weeks*](https://pragprog.com/titles/7lang/seven-more-languages-in-seven-weeks/).
Nobody owes me fourteen languages. I do expect an engineer to have
solved the same problem in radically different ways.

Take two sequences of equal length. At how many positions do they differ?
Here's the same computation twice in Python and once in APL.

```python
def differences(a, b):
    count = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            count += 1
    return count
```

```python
def differences(a, b):
    return sum(x != y for x, y in zip(a, b))
```

```apl
+/≠
```

In APL, `≠` compares the arrays element by element and `+/` sums the
result. Notice where the first shift in thinking happened. We went
from updating a counter to summing comparisons without leaving Python.
In APL, we can operate on the arrays as a whole.

That's what I enjoy about [code_report's exploration of combinators](https://codereport.github.io/B1andPhi1/).
Once you can see all three solutions, you can go back to writing a
perfectly good loop.

I'd like programmers to be just as curious about what happens when
two programs access the same database at once. One of the things
I love about *Designing Data-Intensive Applications* is how much it
shows you about what happens behind a simple-looking database query.
You don't need a high-load system to put that knowledge to use.
It only takes two requests to have a race.

Some of the most important things I've learned about software
engineering came from outside computer science.

Nassim Nicholas Taleb's *Incerto* has had an enormous influence on how
I think about uncertainty, what I can learn from experience and how I
make decisions. That influence extends well beyond software.

One of the most important lessons I took from *Fooled by Randomness*
is how difficult it can be to tell a good decision from a fortunate
outcome.

I can start a project on Monday. Two weeks later I might already be
using the software I built to solve a fairly complex problem of my
own. I can also spend the next six months
regretting almost every engineering decision I made in those two weeks.
At the end of the second week I have a very convincing demonstration
of how well everything went.

**I care at least as much about the cost of being wrong as I do about
the benefits of being right.**

### The languages I admire and the one I choose

I love how much Haskell can tell me about a computation before I read
its implementation. The difference between computing a string and
describing an I/O action that produces a string is right there in the
types: `String` and `IO String`. I want every engineer to understand
that distinction. I have very little desire to organize every application
I write around it.

What I miss most about ReasonML and OCaml when I work in other languages
is how naturally algebraic data types and pattern matching fit together.
I can spell out the possible outcomes of an operation, add one more
tomorrow and have the compiler point out which matches I forgot to
update. Idris takes me somewhere else again: what if the type of the
result could depend on the value of an input?

I love the way Joe Armstrong thought about failure. In Erlang and
Elixir, you can organize a system around isolated processes, messages
and [supervision](https://www.erlang.org/doc/system/design_principles.html).
That changes how you answer the question “what should share memory, and
what should survive this failure?”

I love Clojure's tiny syntax, its collections, late binding and the
experience of changing a running program. I can keep a value around,
try half a dozen functions on it, change one of them and try it again.
That's how I like to work. I also dislike dynamic typing enough that
I wouldn't start a new production project of my own in Clojure or
Ruby today.

For my own projects I almost always choose TypeScript. I like the type
inference in OCaml better. In everyday work, though, TypeScript gives
me a combination I find hard to beat: structural typing, excellent
tooling, fast feedback and an enormous ecosystem. Depending on
the job, I'd also consider Go or Rust, Python with the right team, or
C# where that's the organization's standard.

With agents, static checking is one of the cheapest ways I know to make a
decision stick. Change the input to a [tRPC](https://trpc.io/) procedure
and the compiler can point straight at the broken call in a client
that uses the router's types. No meeting, no reminder to regenerate the client,
no waiting for somebody to visit the screen. I love that property of a
shared stack. It doesn't tell me which version is running in a customer's
browser. I still owe that customer a compatible deployment.

### Use Postgres for everything

I'm firmly in the “use Postgres for everything” camp. Whenever I see
a new project starting with Postgres, Redis, Kafka, Elasticsearch, and
ClickHouse, my first question is how much of that stack we could replace
with Postgres. My second question is what we'd actually lose by doing so.

Postgres is an extraordinarily capable piece of software. I'd much
rather discover its limitations by running into them than spend months
operating five different systems in anticipation of limitations we
might never encounter.

Lately, with new projects, I've been enjoying seeing how far I can get
with just SQLite.

The funny thing is, I love Redis. One of the pleasures of knowing
your data structures and algorithms is that you start recognizing
them in the way people describe their problems. Halfway through an
explanation you realize you're looking at a graph traversal. Sometimes
the requirements for a ranking system read almost word for word like
the API for a Redis sorted set.

What I love about Redis is how many problems I can solve with almost
no application code because somebody has already done a very good job
of implementing and optimizing a handful of data structures.

I love Kafka, too. There's something genuinely beautiful about a
durable log that each consumer can read at its own pace and replay
from wherever it needs to.

I just don't want to operate either of them unless I have to.

## II. Modeling the problem

Ask three people in a company how many active users they have.

Support counts accounts that haven't been disabled. Billing counts
customers with a current paid subscription. The product team counts
people who have used the application in the last thirty days.

You get three different numbers. All three are correct.

Now ask a coding agent to implement `getActiveUsers()`.

### Ontology and the language of a system

I care a great deal about ontology. What things exist in this system?
Which distinctions matter? How do these things relate to one another?
What can change, and what must remain true?

I consider these some of the most important questions in software
design. They become even more important when working with coding
agents. An agent can generate a remarkable amount of plausible code
while the two of us are talking about entirely different things.

Account status, subscription status and user activity are three
different things. A paying customer may not have logged in for thirty
days. Someone on the free plan may use the application every morning.
Putting all three facts behind one `isActive` Boolean doesn't simplify
the domain. It destroys information about it.

This is why I value *ubiquitous language* and *bounded contexts* in
*Domain-Driven Design*. I don't want to convene a committee to decide
which department gets to keep the word *active*. I want the people
who understand each part of the business and the people writing the
software to work out a shared vocabulary for it.

If the product team asks how many paying customers haven't used the
application in thirty days, we need two of those concepts in the same
sentence. I want to be able to recognize both in the requirement, the
query and the test. A glossary is a good place to record that agreement.
It isn't a substitute for reaching it.

### Essential and accidental complexity

Suppose we're building an online store with a price guarantee. Once a
customer starts checkout, we promise to honor the displayed price for
ten minutes, even if the catalog changes in the meantime.

For the purposes of this system, I'll call the running calculation an
*estimate* and the time-limited commitment an *offer*.

You start checkout with a pair of headphones in your cart for $80.
Five minutes later the catalog price goes up to $100. The estimate
is now $100. You can still accept the $80 offer.

What if you click Buy just before the ten minutes are up, but the
request arrives just after? What if you click Buy in two tabs at once?
Deleting half the code won't answer either question. They're
part of the problem itself. In the language of
[*No Silver Bullet*](https://www.cs.unc.edu/techreports/86-020.pdf),
that's essential complexity.

Now suppose the cart, the checkout form and the order summary each keep
an editable copy of the same estimate. We have to know which one to
update first, which notifications to suppress and how to recover if
an update fails.
Who asked for any of that?

[*Out of the Tar Pit*](https://curtclifton.net/papers/MoseleyMarks06a.pdf)
taught me where to look for the complexity we add ourselves: the state
we didn't need to keep and the control flow we invented to keep it
consistent.

I'd keep the estimate and the offer separate even when both say $80.
I'd get rid of the three independently editable copies of the estimate.

I want the same precision in our engineering vocabulary. Take the two
tabs. If I say “don't process the same request twice,” an agent might
quite reasonably deduplicate requests. But two clicks can produce two
distinct requests. What I want to prevent is accepting the same offer
twice. I can ask an agent to implement an algorithm I couldn't reproduce
from memory this morning. If I don't recognize the problem, I won't
know what to ask for.

### Data and behavior

I prefer to separate data from behavior. I understand why Martin Fowler
dislikes the [Anemic Domain Model](https://martinfowler.com/bliki/AnemicDomainModel.html).
If you've paid for an elaborate object model and all it does is ferry
fields between services, what did you buy? My answer is usually to get
rid of the elaborate object model. The pricing rules belong in the domain.
They can live very comfortably there as functions on values.

Separating the rules from the data doesn't mean settling for a bag of
strings and numbers. Suppose only an issued offer can be accepted.
I want the compiler to know the difference between an estimate and
an offer. Here's how I'd express it with algebraic data types, in the
spirit of [*Domain Modeling Made Functional*](https://fsharpforfunandprofit.com/ddd/):

```text
issue    : Estimate × Terms → PendingOffer
accept   : PendingOffer × Instant → Accepted | Expired
```

In this sketch you can't pass an estimate to `accept`. You **can** pass
an expired offer. The deadline might have passed while the customer was
reading it. We still have a decision to make at runtime. And the types
alone can't tell us who wins if two people try to accept the same offer
at once. We have to settle that when we write the result.

Sometimes I want two values with exactly the same representation to
be impossible to confuse. An `OfferId` and a `CustomerId` may both
travel over the wire as strings. I want a type error if you swap them.
I love that TypeScript lets me keep structural typing almost everywhere
and use branded types for the few nominal distinctions I care about.
I don't need two class hierarchies or a special collection API for either.

The interesting question is who gets to construct these IDs. If you
cast a string at every call site, the types are just decoration.
Parse external data at the boundary, check
the constraints you can actually establish there and carry the result
forward. That's the idea in [*Parse, don't validate*](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/).
A well-formed ID still doesn't establish that the record exists or that
this customer owns it.

Remember the three ways to count mismatches? Ask me to total an offer
and I may not care whether you use a loop, `reduce` or a pipeline the
project already uses. I care very much
about `sum + line.price` if all I know about those two values is that
they're floating-point numbers.

Which currency? What precision did we agree to accept? Do we round each
line or the invoice? If the contract says to reject amounts with more
than four decimal places, reject them when you construct the value.
If the types distinguish currencies, make it impossible to add amounts
in incompatible currencies. If you only know the currencies at runtime,
reject the mismatch then. Give me a `Money` type and arithmetic that
answers those questions before you sell me a nicer spelling of `sumBy`.

### Programming with flags

I have a particular dislike for what I call programming with flags.
Here's one way to keep track of what happened to an offer:

```ts
type OfferFlags = {
  issued: boolean
  accepted: boolean
  withdrawn: boolean
  expired: boolean
}
```

Four Boolean fields. Sixteen combinations. How many of them make
sense? Can the store withdraw an offer the customer has already
accepted? Who sets `expired` to `true` at precisely the right instant?
What happens if that job runs late?

We've managed to introduce a scheduling problem into a data model.

I'd rather record the facts. In our store, issuing an offer fixes
its terms and its deadline. We keep those facts even after the
customer accepts the offer or the store withdraws it. What we
don't allow is for the same offer to be both accepted and withdrawn.

```ts
type IssuedTerms = {
  terms: Terms
  issuedAt: Instant
  expiresAt: Instant
}

type PendingOffer = IssuedTerms & { status: 'pending' }
type Offer =
  | PendingOffer
  | (IssuedTerms & { status: 'accepted'; acceptedAt: Instant })
  | (IssuedTerms & { status: 'withdrawn'; withdrawnAt: Instant })
```

Notice what's missing. *Pending* means nobody has accepted or withdrawn
the offer. It doesn't mean the offer is still open. At noon we can
accept it. Ten minutes later we can't. Nothing in the database has
to change in the meantime. We just check `now >= expiresAt`.
If we also need to send a reminder when it expires, whether we sent
it is a separate fact worth recording.

I'm perfectly happy for a function to return a Boolean. I'm also
happy to model independent facts independently. An offer can be on
screen while a refresh is in progress. What I object to is making
every reader reconstruct a state machine from a handful of flags
and trusting every writer to keep them in sync.

### Values, identity and time

Say I bought those headphones for $80 on Tuesday. On Friday I
download the receipt again and it says $100. Somewhere in the code,
somebody looked up the price of the right product at the wrong time.

The product ID is the same on Tuesday and Friday. The price isn't.
That's the distinction between identity and value that I like so much
in [*Simple Made Easy*](https://www.infoq.com/presentations/Simple-Made-Easy/)
and Clojure's [model of state](https://clojure.org/about/state).
Keep the ID and you can look up the product as it is today. If you
want to know what I paid on Tuesday, keep the amount I paid.

The interesting question is when to stop following the catalog.
While I'm shopping, I want the estimate to change whenever I edit my
cart or the store changes a price. This is exactly what I like signals
for. Express the total as a function of the cart and the current prices.
There's no second, writable total for a dozen event handlers to keep
in sync.

It would be tempting to take a snapshot when I click Buy. In our store
that's already too late. The store committed to $80 when I started
checkout. *That's* when we need to capture the price. When I click Buy,
we record which offer I accepted.

Notice the asymmetry. I'm free to walk away from the purchase. The
store isn't free to walk away from the price it offered me.

For ten minutes the store has effectively given me an option. One
party has a choice and the other has an obligation. I'd like that
distinction to survive the trip from the business agreement to the
data model.

I have no objection to building that offer by filling a mutable map in
a loop. If nobody else can see the map yet, who am I protecting by
copying it on every insert? What I object to is editing the cart and
silently changing the offer because the two still share that map.
In Clojure I can build the map with [transients](https://clojure.org/reference/transients)
and put the immutable result of `persistent!` in the offer. In another
language a local variable may be all I need.

## III. How I want application code to read

Now I know what the customer can accept and what we have to remember
about it. I want to open the code for accepting an offer and read what
happens, in order, from top to bottom. I resent having to open six
files to do that.

### The damage done by Clean Code

I can't stand Robert C. Martin's *Clean Code* or *Clean Architecture*
and say so at every opportunity.
I think their influence on ordinary application development has been
actively harmful. I've seen people learn to be embarrassed by an ordinary
procedure and quite unembarrassed by the hundreds of files they put in
its place.

Here's what I object to. A customer clicks Buy. I can find the
controller, the input port, the interactor, the output port, the presenter,
the repository interface, its implementation and a mapper. Every piece
has a respectable name. I still can't tell you whether we honored the
$80 price. To answer that I have to reconstruct the procedure
that somebody took apart in the name of readability.

I'm not claiming either book prescribes that exact directory tree.
I object to the design reflex they encourage. If those two books are
your entire education in software design, please read considerably more
before prescribing an architecture to somebody else.

If you want to understand how I write code, start with the chapters on
design and routines in *Code Complete*. That's the book I'd put in a
programmer's hands before *Clean Code*.
I strongly disagree with treating small functions as a design goal. When
someone shows me a long routine, my first question is where they got lost.
Sometimes I get lost on line four, at a perfectly named call to `prepare()`.
Sometimes I can follow the whole thing without leaving the page.

### The limits of decomposition

“One responsibility” is an extraordinarily poor stopping rule. Parsing
a document is one responsibility. Tokenizing it is one. Recognizing a
number is one. I can keep going until every piece is trivial and the
program is incomprehensible. Each cut buys some local simplicity at the
price of another relationship the reader has to reconstruct.

Dmitry Karlovsky's [critique of SOLID](https://habr.com/ru/articles/930428/)
and his alternative [VALID](https://page.hyoo.ru/#!=5ho5f_9tinbe) are
much closer to my thinking. The sources are in Russian. Here's what I
take from them:

- **Limited decomposition.** Stop when understanding the connections
  costs more than understanding the thing you split.
- **Interface compatibility.** I'll happily edit a pricing function when
  the pricing rule changes. Tell me which clients must keep working.
  [Open/closed](https://habr.com/ru/articles/717452/) is a lousy reason
  to keep three generations of pricing strategies alive.
- **Ascetic requirements.** If the algorithm needs an iterable, don't
  demand a particular collection class. Nor do I want a new interface
  for every caller offended by an extra method.
- **Variance typing.** Work out which values the consumer supplies and
  which it receives. Know what substitutions the type system permits.
  There's still a separate question about behavior: two stores with
  identical signatures might disagree about when a write becomes visible.
- **Dependency diversity.** Import an ordinary pure function. Pass
  request data as arguments. Supply a clock through the environment if
  that suits the runtime. I don't want one injection mechanism imposed on
  every relationship in the program.

The last thing I want from this list is five new initials to cite in
code review. Show me the change that gets harder, the client that breaks,
or the dependency the caller shouldn't have to supply.

### Procedures and the functional core

I wrote procedural code long before I worked with agents. I also spent
a lot of time writing ReasonML, and I love the way Rich Hickey talks
about values.

Back at the store, I've just clicked Buy. Is the $80 offer still
valid, or are my ten minutes up? I want a pure function to answer
that question and a procedure that tells me what happens next.

I part company with a purely declarative approach when the order of
events matters to the business. First we commit the acceptance.
Then we tell the customer. I want to read those steps in that order.

Where can the operation stop? What has already changed by then?
What can the caller try again? A class-per-verb design can turn a
five-minute read into a tour of the repository. I prefer a
direct procedure with early returns. I'll pull a decision out of that
procedure if doing so means the caller no longer has to understand a
rule, follow a protocol or coordinate several moving parts. Line count
tells me very little about that.

I prefer to [divide a system by the decisions worth hiding](https://wstomv.win.tue.nl/edu/2ip30/references/criteria_for_modularization.pdf),
not by the steps it performs. That's how I reconcile my enthusiasm for
procedures with [information hiding](https://stevemcconnell.com/wp-content/uploads/2017/08/MIAInformationHiding.pdf).
The procedure shows the order. The offer policy hides the rules that
determine which offer, if any, the customer can still accept. A preview
and an actual acceptance shouldn't have to reconstruct those rules separately.

One of my favorite things about *Refactoring* is that
[Inline Function](https://refactoring.com/catalog/inlineFunction.html)
is as much a refactoring as [Extract Function](https://refactoring.com/catalog/extractFunction.html).
Try replacing the call to `prepare()` with its body. If we refresh the
price just before asking the customer to accept it, I want the reader
to see that.

### Let the architecture emerge

I'd start with a file of RPC procedures. Really. Give me `issueOffer`,
`acceptOffer` and `withdrawOffer`, a few queries and the pure functions
that make the decisions. That's the appeal of a functional core with
an imperative shell. Sometimes the shell is thirty lines of glue with a
little repetition between procedures. I can live with that.

I dislike REST as the default for API design. If the business already
has a perfectly good verb, I don't want to spend a meeting deciding
which noun to POST to. RPC lets me get back to the question of what
acceptance means. If clients already depend on a public HTTP contract,
of course, we should honor it.

As the application grows I'd much rather find the relevant code together
under `offers/` than fish it out of `controllers/`, `models/`, `schemas/`,
`repositories/` and `services/`. I like vertical slices. I don't think
calling something a “feature” tells me where the cut belongs. Does a
change to a product invalidate outstanding offers? Who can renegotiate
one? The answers may teach us where the catalog ends and the sales
agreement begins. I'll take bounded contexts and the distinction between
core and supporting subdomains without pretending I can draw
the right map on day one.

I can care intensely about the difference between an estimate and an
offer on day one and still keep them in the same file. A distinction
in the model doesn't require a package boundary.

I have very little confidence in my ability to predict the architecture
a product will need six months from now. These days I'm often surprised
by what we need six weeks from now.

What I can do is pay attention to the cost of being wrong.

If I put two functions in the same file and later discover they belong
in different modules, I move them. If I split the same functionality
across independently deployed services and later discover that every
meaningful operation requires coordinating both of them, I have a
considerably more expensive problem.

**Both decisions might be wrong. They are not equally expensive mistakes.**

I'm told that coding agents make refactoring remarkably cheap. I agree.
I'd still prefer to spend their time building something I need.

### Rails is a good product. I still dislike Active Record.

I just complained about having to look in `controllers/` and `models/`.
One of my favorite things about Rails is that I know exactly where to
find the controllers and models in an application I've never seen before.

I like MVC and MVVM. Left to my own devices, I'd still put the code for
offers together under `offers/`. What I admire about Rails is how much
it gets out of convention over configuration. Think how much documentation
you'd have to maintain to teach a fresh agent the same things about a
project where every author got to invent a new layout.

If you want to know what interests me about object orientation, look
at *Object Thinking* and *Elegant Objects*.
You'll find much more of it there than in a class hierarchy built around
database tables. What I find worth studying and what I reach for at
the keyboard are two different things. In my own application code I
still want to see the procedure.

*Patterns of Enterprise Application Architecture* gives me names
for several choices here: [Transaction Script](https://martinfowler.com/eaaCatalog/transactionScript.html),
[Domain Model](https://martinfowler.com/eaaCatalog/domainModel.html) and
[Active Record](https://martinfowler.com/eaaCatalog/activeRecord.html).
Having a vocabulary for a pattern doesn't commit me to liking it.

I'd rather use explicit queries and writes than build my domain
model around Active Record. If reading a property can fetch related
records and saving the object can trigger unrelated work, I can no
longer tell from the procedure what data it used, what it changed or
when. I want to see what we query, what we decide based on those values
and when we commit. This doesn't require three layers. A
named query and a short procedure using the project's ORM can do it.
Straightforward persistence with visible effects is a poor reason to migrate.

For the offer, I want to see which version we read, what terms the customer
saw and whether the write still applies to that version. A method named
`offer.accept()` could be a perfectly good way to decide whether to
accept the offer based on the values at hand. If it also reads
today's catalog and sends an email on save, the same pleasant syntax hides
two facts I need to review. [ROM](https://hanakai.org/rom) in Ruby and
[Drizzle queries](https://orm.drizzle.team/docs/select) in TypeScript are
examples of the explicit data access I prefer.

### Where the decision becomes a fact

Suppose the terms of a given offer version can't change. Here's a
first pass at the operation, omitting transport details. For now I'm
assuming we check the deadline once we hold the lock.

```text
acceptOffer(customer, id, versionSeen):
    return db.transaction(tx =>
        offer = tx.findOfferForUpdate(id, customer.id)
        if absent(offer):                 return NotFound
        if offer.version != versionSeen:  return TermsChanged
        if offer.status == 'accepted':    return AlreadyAccepted
        if offer.status == 'withdrawn':   return Withdrawn

        decision = accept(offer, clock.now())
        if decision is Expired:           return Expired

        tx.saveAcceptance(decision)
        tx.enqueueConfirmation(decision.id)
        return Accepted(decision.id)
    )
```

Here we save the acceptance and the job to send the confirmation as
durable records in the same database transaction. If we committed the
acceptance first and then queued the job in another system, a crash
between the two could leave us with an accepted offer and no job to
send the confirmation.
A worker sends the confirmation later. You can see where to ask about
duplicate delivery, and where to change the decision if the offer must
instead be valid at commit. A lock only helps if competing writers respect
the same protocol. The value of the sketch is that we can argue about
those things without having to discover an `after_commit` callback first.

### Errors are part of the model

`TermsChanged` is an answer. The customer needs to see the new terms.
If we know which terms changed, we can put that information in the
corresponding case of an algebraic data type. I want the caller to have
to handle that possibility. A `Result` is often enough; sometimes the
alternatives deserve names of their own.

If the database connection disappears unexpectedly, I generally want
the operation to fail loudly. Catch the exception at the request boundary, log
enough to diagnose it and return a server error. Don't force every
function between the driver and the controller to enumerate everything
that can go wrong with a computer. But if a connection drops during
commit, we may have accepted the offer without the customer ever
getting an answer.
“Outcome unknown” deserves a recovery path if the caller needs to retry.
An HTTP 500 is no evidence of a rollback.

I think every engineer should know [Railway Oriented
Programming](https://fsharpforfunandprofit.com/rop/). I love `Maybe` and
`Either` when they let me read straight through a series of operations
that share a failure path. This style comes naturally in ReasonML.
Ruby gets surprisingly far with [dry-monads](https://dry-rb.org/gems/dry-monads/). In Clojure
I'd sooner use the language's conventions around `nil` and `some->`
than replace half the vocabulary of the program to make it monadic.

I hate reading `if err != nil` over and over in Go when all those
branches do is pass the error up the stack. I want the error to be
explicit. I hate losing sight of the operation in all that repetition.

I wouldn't go to the other extreme and bring Effect into an ordinary
TypeScript application just to avoid repeating myself. I don't want to
impose another runtime and another way to write, compose and debug the whole program
to enjoy one good idea. If the language fights you at every call site,
learn from the idea and leave the syntax behind.

## IV. Building the machinery

There's a kind of simplicity I have very little patience for: the kind
that makes a library easy to implement by making every application
built on top of it harder to write.

When I read application code, how much of it tells me something about
*this particular application*? That's what I mean by **semantic density**.
Take the last two writes in the procedure we just looked at:

```text
db.transaction(tx =>
    tx.saveAcceptance(decision)
    tx.enqueueConfirmation(decision.id)
)
```

I can see that we record the acceptance and queue a confirmation in
the same transaction. I can't see how we borrow a connection from the
pool, roll back on failure or return the connection. Good. I want the
database library to take care of all that.

Now imagine the ORM lets me register an `after_save` callback on the
acceptance record. I put `enqueueConfirmation` in that callback and
delete it from the procedure. The callback still queues the confirmation
inside the same transaction. All I see in the procedure now is
`tx.saveAcceptance(decision)`.

Worse, suppose we import last year's sales. Is it safe to call
`saveAcceptance` for each one, or are we about to send thousands of
people a very late confirmation?

That's where I draw the line between systems code and application code.
I want a job queue to handle claiming work and renewing leases. I'd
happily build that machinery once if I couldn't find a good library.
I don't want the queue or the ORM deciding which business operations
send email. That's a decision I want to read in the operation itself.

The same distinction applies to transactions. I'm delighted to let
the library handle a rollback. Am I willing to let a framework decide
which writes roll back together?

### Specific and general code

Suppose we've written two hundred operations. Every one checks a
permission and runs the rest of the procedure in a single transaction.
We could move both steps out of each procedure and into the framework:

```text
defineOperation({
    permission: "offers:accept",
    transaction: true,
    run: (tx, input) => acceptOfferInTransaction(tx, input)
})
```

Let's give this design every advantage. It fits all two hundred
operations beautifully. Say we save two lines per operation. That's four
hundred lines I never have to read again.

Operation 201 needs to reserve some stock, commit the reservation,
wait for a payment provider to authorize the charge, then record the
outcome. We don't want to hold a database transaction open while we
wait. Here's the part of the procedure I want to be able to write:

```text
reservation = db.transaction(tx => reserveStock(tx, order))
result = payments.authorize(order)
db.transaction(tx => recordOutcome(tx, reservation, result))
```

“You decomposed it wrong. Those should be separate operations.”

Fine. I've split the work into three functions. I still need somewhere
to call them in that order, with those transaction boundaries. If I can
turn off the wrapper and write those three lines, we have very little
to argue about. If I have to extend the framework to describe a sequence
I could already express in the language, I want my four hundred lines back.

What worries me is how reasonable the next step sounds. We could
add just one more option to `defineOperation`. Then another for
operation 202. That's the trap Sandi Metz describes in
[*The Wrong Abstraction*](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction).
At some point we're doing more work to preserve the abstraction than
we ever did writing the code it replaced.

How was I supposed to know, looking at the first two hundred operations,
what the next one would need? I wasn't.

This reminds me of Taleb's Thanksgiving turkey.

Every morning, a man comes to feed the turkey. Every day provides
another observation supporting the turkey's belief that the man has
its best interests at heart. By the Wednesday before Thanksgiving,
the turkey has accumulated an extraordinary amount of evidence in
favor of that hypothesis.

Unfortunately for the turkey, tomorrow is Thanksgiving.

Two hundred operations are excellent evidence that a particular pattern
has been useful two hundred times. They aren't proof that the pattern
describes a fundamental property of the business.

There's an important distinction here. I have no objection to
generalizing from experience. That's a significant part of what
experience is good for. **What bothers me is making it unnecessarily
expensive to discover that a generalization was wrong.**

I'd much rather design software that accommodates requirements I failed
to anticipate than become better at pretending I can anticipate them.

That's why I'd happily repeat `authorize(...)` and `db.transaction(...)`.
Give me a good way to express permissions and a good transaction API.
Let me decide how to put them together.

Notice how much general-purpose code I'm asking for here. I want the
same transaction machinery to work for all two hundred and one
operations. What I want to keep specific to each operation is how it
uses that machinery.

You can see the same choice at almost every level of a user interface.
Take it to both extremes.

At one end, every screen is a one-off. You write the markup, the
styles, the interactions, everything from scratch. Even the Buy button
gets its own hand-written styles on every page. Want to change one
button? It's right there. Want to change what a button looks like
throughout the product? Good luck finding them all.

At the other end, you write a single program capable of rendering
every screen in the product. The backend sends a JSON description
of the layout, the data to display and the actions available to the
user. The client interprets it.

I wouldn't pretend these are equally bad ideas. I had to go out of my
way to make the first one ridiculous. The second is a form of
backend-driven UI, and there are very good reasons to build one.
On mobile, for instance, you can ship a new screen without waiting
for users to update the app, provided their version of the interpreter
already understands everything on that screen.

That last condition is where the work went. Suppose a new checkout
screen needs an interaction the interpreter doesn't support. What
would have been a few lines of code on one screen is now a proposal
to extend a language. How do we express the interaction in JSON?
What does each client do with it? What do we send to older clients?
If we keep adding ways to customize the renderer, eventually the
configuration for a screen can be harder to write than the screen itself.

For most applications I'd rather have a UI kit, some layout primitives
and a library of widgets specific to the product. I want to be able to
reuse the whole offer panel, right down to the countdown on the Buy
button. I still want to write the page that puts two offers side by
side. That's the same freedom I wanted for operation 201.

### Explicit dependencies, implicit wiring

I'd happily write two hundred operations before introducing a framework
for them. I'd put a payment provider behind an interface on day one.

Go back to operation 201. We've reserved the stock. Now I want to see
what happens if the payment provider declines the charge. Then I want
to try something nastier: the provider authorizes the charge, but we
never get the response. I want to run the real checkout code and choose
which of those two things happens.

I've integrated enough payment providers to expect a second one sooner
or later. I don't think YAGNI obliges me to forget what I learned on
the last project. But even if we never sign another contract, I already
need two implementations: the one that talks to the provider and the
one I control in tests.

I'd make the same argument for a [Repository](https://martinfowler.com/eaaCatalog/repository.html).
I have no plans to replace PostgreSQL with MySQL. I still want to run
the offer acceptance procedure against a store I control. If all the
repository buys me is a new name for every method on the query builder,
I'd rather use the query builder.

Optionality is one of the ideas from Taleb that I find myself using
almost every day, in software and elsewhere.

The distinction I care about is whether an abstraction creates options
or takes them away. A payment provider interface gives me another way
to run the application. An operation framework that dictates the shape
of every business procedure can take hundreds of possibilities away
from me.

Both are abstractions. I have very different opinions about them.

I'm quite willing to pay for an option I may never exercise. I don't
need to know which particular combination of primitives I'll want next
month to appreciate the freedom to combine them.

**One of the things I'm buying when I invest in good primitives is the
freedom to be surprised.**

I love how ordinary a business operation can look in Ruby with
[dry-rb](https://dry-rb.org/) and [Hanami](https://hanakai.org/learn/hanami/v2.2/app/container-and-components).
Take Tim Riley's [functional command objects](https://www.icelab.com.au/notes/functional-command-objects-in-ruby).
Give the checkout operation a payment provider when you construct it.
Give it an order when you call it. A closure can do the same job.

With [dry-auto_inject](https://github.com/dry-rb/dry-auto_inject), the
class declares which dependencies it needs. The library writes the
constructor for me and gets the defaults from a container. I can still
pass in my own provider. Naming dependencies with strings makes it
harder to navigate to a definition, but I can see what the operation
needs. Bury a service locator halfway down the call stack and I have
to read the implementation to find out.

I also want to pay for initialization only when I need it. Why should
one pricing test boot the entire application? Why should starting my
development server mean loading every driver, constructing every service
and opening every HTTP connection pool before I've made a single request?
Lazy loading and initialization can make both the server and the tests
start faster. I still don't want every function to have access to the
whole application.

### Thinking in algebraic effects

I love the way algebraic effects make me think about a program,
especially when I'm working in a language that doesn't support them.
What does this computation need to ask of the outside world, and who
gets to answer?

Take the simplest example: reading the current time. Our checkout
procedure has to decide *when* to check whether the offer has expired.
Why should it also decide where “now” comes from?

What I loved about [dry-effects](https://github.com/dry-rb/dry-effects)
in Ruby was how easily I could answer that question from outside the
procedure. Give me two fresh copies of the ten-minute offer we issued
at noon and I can run the real checkout code on either side of the
deadline, a fraction of a second apart. In pseudocode:

```text
withCurrentTime(12:09:59) { acceptOffer(customer, id, version) }  → Accepted
withCurrentTime(12:10:01) { acceptOffer(customer, id, version) }  → Expired
```

Each call asks for the time in exactly the same way. The handler
around it supplies a different answer. Neither test changes what
time it is for anyone else.

In a language without effect handlers, I might pass in a clock.
For the pure function that decides whether to accept the offer, I
just pass in `now`. That's the payoff I want from studying a different
model of computation. I see a design choice where I used to see a
call to the system clock.

### The cost of magic

If you want to sell me on a bit of programming magic, show me what
happens when I make a mistake.

Suppose our server returns `201` with an acceptance ID or `409` with
revised terms. With [Hono RPC](https://hono.dev/docs/guides/rpc#status-code),
my compiler can tell me I've tried to read `acceptanceId` in the
`409` branch. I never wrote a response type on the client. I'll happily
let a library author sweat over recursive types for that kind of magic.
If the diagnostic takes a page of internal types to explain my mistake,
the author has passed the bill back to me.

If OpenAPI is where we design the contract, by all means generate
clients, validators and contract tests from it. When both ends can
share TypeScript types, I'd much rather use [tRPC](https://trpc.io/)
or Hono and skip the generation step. One less thing to go stale.

I've worked on Ruby applications where a search for a method by name
turned up every call and no definition. Somebody had assembled the
name at runtime and passed it to `define_method`. That's the kind of
magic I hate. I have the same objection to reflection and macros
when they save me a little typing at the expense of code navigation,
static checks or a useful stack trace.

Take CSS-in-JS. I think we'd have been better off without it. I don't
want to ship JavaScript to [generate styles in the browser](https://styled-components.com/docs/advanced).
Moving that work to [build time](https://vanilla-extract.style/) gets
it out of the browser, but now the way I write styles ties me to a
particular build pipeline. I dislike both approaches for different reasons.

If I want to write CSS, give me CSS Modules. If I'm throwing together
a small project in a hurry, I'm happy to use Tailwind. Better
yet, give me a good UI kit and a few layout primitives so I hardly
have to write any styles at all.

I'm even less willing to let a build tool change what my code means.
That's what bothers me about Svelte's [runes](https://svelte.dev/docs/svelte/what-are-runes).
They look like ordinary function calls. They're compiler syntax.

I love a good DSL. Give me a discount table I can print, save and
pass to a test, and an interpreter I can step through in a debugger.
That's why I prefer to express the language as data.

### Composition at every scale

I keep coming back to a question from SICP. Once I've combined a few
primitives into something useful, can I use the result as a primitive
in its own right?

I love how often the answer in Clojure is yes. Filter a sequence,
map a function over the result and you still have a sequence. You
can feed it right back into the same [small vocabulary of operations](https://clojure.org/reference/sequences).

One of my favorite examples is relational algebra. Filter a relation,
join it with another relation, project a subset of its attributes.
What do you get back? Another relation.

Even Active Record, which I've spent several paragraphs complaining
about, gets this particular idea right.

```ruby
open_offers = Offer.where(status: :pending).where("expires_at > ?", now)
customer_offers = open_offers.where(customer_id: customer.id)
expiring_soon = customer_offers.where("expires_at <= ?", now + 1.minute)
                               .order(:expires_at)
```

Each intermediate result is an [ActiveRecord::Relation](https://guides.rubyonrails.org/active_record_querying.html)
I can name, pass around, reuse and compose further. None of those
assignments needs to fetch a single offer from the database.
I wish considerably more application libraries worked this way.

The same idea gets more interesting when the pieces don't all have
the same type. Take payment authorization in operation 201. It
might involve choosing a provider, translating its response
and making sure a retry doesn't authorize the same payment twice.
That's a substantial program in its own right. To the person writing
checkout, it's one operation. They need to know what they can safely
retry. They shouldn't have to implement that guarantee themselves.

I want to compose the behavior of a screen as easily as I compose
the screen itself. With [reactive models](https://t.me/achendemerov/18),
I can [combine search and pagination](https://gist.github.com/osovv/2ffef53b9142c638755e819017682473)
into a model for browsing offers. Then I can use that model twice:
one list for open offers, another for expired ones. A single search
filters both lists, but I can turn the page in one without disturbing
the other. None of that logic needs a browser.

That's what I mean by a fractal architecture. **A good abstraction at
one level becomes a primitive at the next.** I don't need every procedure
to be reusable. I want the freedom to put the useful ones together in
ways their authors never anticipated.

### Good primitives make for good procedures

I still think a straightforward procedure is the best way to express
most application logic. That's one of the tests I apply to a library:
after I adopt it, can I still write one?

If I need to wait for an event, give me a way to wait for an event.
I already have `if`, loops, local variables and functions. I can put
the wait inside a branch, repeat it or wrap the whole procedure in a
function somebody else can call. That's what I like about Reatom's
approach to [sampling](https://v1001.reatom.dev/handbook/sampling/).

It's also what frustrates me about RxJS. I don't want to learn hundreds
of operators just to find out which combination expresses a sequence
I already know how to write. Some of those operators capture genuinely
difficult problems of ordering and concurrency. Give me those when I
need them. But if every slight variation calls for another specialized
operator, I start to wonder what the original primitives got wrong.

I judge my own primitives the same way, whether they're in a library
or a single project. What can the next person build with them that
I never thought of?

## V. How I know a program works

We promised the customer those headphones for $80. Five minutes later
they clicked Buy. How do I know we kept our promise?

I could show you a passing test that checks the offer is valid for
ten minutes. It would still pass if checkout ignored the offer and
charged the customer $100.

That's the first question I ask about a check: **would it fail if the
thing I care about were broken?**

### Tests should let me throw the implementation away

Give me a class with one public operation and five private methods. I want
**zero tests that target those private methods**. Exercise the operation,
including its failures. I should be able to inline all five methods tomorrow.
Don't manufacture interfaces so tests can replace each step and assert that
the steps called one another.

I do want direct tests for important algorithms with a contract of their
own. A calendar rule can deserve hundreds of generated cases. Don't replay
all of them through a browser. Check separately that the application supplies
the right calendar. Whether the runner calls this a unit test is immaterial.

I use the [Testing Trophy](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications)
to decide where to spend my testing effort. Start by making invalid
states impossible. Put most of the effort into automated tests that
exercise real components together. Save full-system tests for things
that can break only in the assembled product. If you start the whole
system for every variation, both the number of cases and the cost per
case can grow. Measure both before you set a test budget.

### Fractal testing

I test software much the way I like to build it. What looks like a
single operation from the outside can be a whole working application
when you look inside. That's what I like about
[fractal testing](https://habr.com/ru/articles/510824/) (in Russian).

Take our ten-minute offer. I'd test the expiration rule directly,
including the exact instant the offer expires. I can try as many
timestamps as I like without starting a server.

Now call `acceptOffer` with an expired offer and check the test
database. I expect no record of acceptance and no job in the queue.
The expiration rule can be perfectly correct and the procedure can
still queue the email before checking it.

Now run checkout. Issue the offer at $80, raise the catalog price to
$100 and buy the headphones five minutes later. Give me a payment
provider I control and let me see how much we asked it to charge.
We could have accepted the right offer and still sent the wrong amount.

Here's the part I care about most. **I don't mock the expiration rule
when I test acceptance. I don't mock acceptance when I test checkout.**
At each scale I treat the component as a small application. I come in
through its public interface, run the real code inside and control the
world outside. Each test has a new question to answer. I don't need
to repeat every timestamp at every scale.

The same goes for a UI. I can test the search and pagination models
together without rendering a button. I still want to open the page
in a browser and find out whether Back actually restores my search.
The [testing guide](skills/vv-verification/references/strategy.md)
goes into more detail.

At every level, I want the test to know only what a consumer needs to
know. Find the button by its accessible name or a stable test ID across
translations. Its position in the DOM is as much an implementation
detail as the name of a private method.

### Beyond the test suite

I can ruin the $80 checkout test with one perfectly respectable piece
of engineering advice: don't repeat yourself.

Why hardcode $80 in the assertion? We already have a function that
calculates the cart total.

If checkout makes the same mistake, the test and the implementation
both consult today's catalog. They agree on $100. The only person who
disagrees is the customer.

I like reusing code. I draw the line at letting the program tell me
what answer I should have expected from it. In this test I know the
answer because I know the price we offered. That's where the $80
comes from.

What interests me about property-based testing is how much further
I can take that one observation. The catalog price can double, drop
by a cent or change a dozen times. As long as the customer accepts
the same valid offer, the amount we ask the payment provider to charge
should stay the same. I can generate a great many price histories
without writing a second pricing engine to tell me who's right.

And sometimes I want to turn the experiment around. I know exactly
how I'd break checkout: replace the agreed price with the current
one. Would my tests catch me? That's the appeal of mutation testing.

The part of formal verification I find most humbling is deciding
what to prove. Suppose I prove that every successful
purchase under our price guarantee honors the agreed price. I can
give you an implementation that satisfies that property in one line.
It rejects every purchase.

I'd also like to say when a purchase must succeed. Trying to write
that down gets me right back to the customer who clicked Buy a moment
before the offer expired. Which instant counts? I love that a question
about proof can send me back to the people who designed checkout.
I've studied formal verification a little, and I'm particularly
interested in [Lean](https://lean-lang.org/).

Even if the proof covers every ordering of events my model allows,
I still have to show that the checkout we actually deployed obeys
the assumptions I made in the model.

I can review a change and find nothing wrong with it. I can watch a
test pass. I can still have no idea whether we kept our promise to
the customer. I'd rather say that out loud than invent a defect or
declare the work done.

### Exploratory programming

One of my favorite things about Clojure's REPL is the ability to keep an
interesting value around, redefine a function and try it again without
reconstructing the world that produced the value. Late binding and the
separation of data from the code operating on it make that a lovely
way to work. A development server that reloads the whole application
when I save a file isn't the same experience.

“Write a failing test and make it green” leaves out a part of programming
I care deeply about. Sometimes I don't know what the assertion should
be. I don't even know which question to ask yet.

Suppose a user hits Back and sees the wrong offers. Let me prepare
a list long enough to reach page 17, change a filter, inspect the
history entries and hold one response in flight. Now let me try
the same thing with the responses arriving in reverse order.
Did we lose the old page number? Did a delayed edit overwrite the
restored URL? Is the URL right while the rows are wrong?
I might want to keep the data, change one
function and run just the last two operations again.

Once I understand the failure, I can use the product contract to decide
what should have happened and keep a regression test for it. Observing
what the old version did is a way to learn about it, not a reason to
require that behavior forever.

## VI. What changes when agents write the code

Most of my opinions about software design haven't changed since I
started working with coding agents. What's changed is who I'm designing
for. I still want a business procedure to be easy to read from top to
bottom. These days, the next reader is likely to be another agent.

**Ideally, I'll never have to read it myself.**

On a typical day I work with dozens of agents across several projects.
There's still only one of me. If I spend every hour I save on
implementation reviewing the code they wrote, I've traded one
full-time job for a much harder one. Even on a single project, the
agents can produce more changes in a day than I can reasonably review.

There's another consequence of that productivity that took me a while
to appreciate. Time passes at a very different rate inside my projects
these days.

In a week, a project can go through an amount of change that would once
have taken us six months. Sometimes a year. I still get seven nights to
sleep on the decisions we make along the way.

I used to have time to live with an interface before a dozen other parts
of the application came to depend on it. I could change my mind over
lunch, discuss it with a colleague the next morning and try something
different on Thursday. Sometimes the requirements changed before we
got around to building the thing at all.

Today I can go to bed having approved a perfectly reasonable experiment
and wake up to find that it's become an architectural decision.

I haven't noticed the people asking us to build software responding to
all this extra productivity by giving us more time to think. We're
attempting considerably more ambitious things in considerably less time.

**The project can live through six months of engineering decisions in
a week. I can't.**

That's one reason I'm so interested in designing an environment in
which good engineering decisions don't depend on my being awake when
they're made.

There are already plenty of engineering problems I'd trust a good
model to solve better than I could. If it can show me a better way
to build the system, I'll happily throw out advice I've given in
this very essay.

But suppose it's Friday afternoon and we still can't rule out charging
a customer twice. Do we ship?

How smart does the model have to be before that's its decision?

I'm afraid of missing a deadline. I'm afraid of getting a production
release wrong. The agents I work with today are afraid of neither.
They can give me an excellent account of what could go wrong. I'm
the one who has to answer for it if it does.

This is where another of Taleb's ideas matters to me. Intelligence
and skin in the game are two very different things. I can buy an
extraordinary amount of the former for a few dollars. I haven't found
a subscription plan for the latter.

And I should be careful about how much credit I give myself here.
If we charge somebody twice, it's their money that's missing from
their account on Saturday morning. Depending on the circumstances,
I may have considerably less skin in the game than they do.

That's precisely why I want the agents involved in the decision.
I want them to tell me whether they'd accept the change and whether
they'd ship it today. Those answers can differ. The fix might work
exactly as intended once all the workers have been updated, but can
an old worker and a new one charge the same customer during the
rollout? I'd like to know that before I say yes to a release.

So yes, I want to review the design of a new system. If we're changing
how we prevent a customer from being charged twice, I may want to read
every line of that change. I want that to be a choice I make about
this particular change, not the price of getting any work done at all.

That's one reason I want agents to know my engineering preferences.
I expect an agent to investigate a problem, challenge my assumptions,
design a solution and find out whether it works. Part of the judgment
I'm asking it to exercise is knowing when to bring me in.

### The questions worth bringing back

I rarely sit down and write a spec on my own. I usually bring an
idea or a ticket to an agent and start a conversation. If we need
a spec, we write it together.

Remember the assumption I made in `acceptOffer`? We acquire the
database lock and *then* read the clock. A few lines apart, those
two calls raise a question:

> The customer clicked Buy with two seconds left on the countdown.
> We spent three seconds waiting for the lock. Do we still owe them
> the $80 price?

A good agent can figure this out even in a spectacular mess of a
codebase. Why make it reconstruct the order of events from a dozen
callbacks or piece together the state of an offer from four flags?

**I think good engineering improves the odds that the agent will ask
the right question. Ideally, it won't have to ask me.**

Suppose our UX guidelines already say that if a customer acts while
the countdown still shows time left, we honor the price. There's my
answer. The customer made the deadline. We didn't.

If I've asked the agent to fix checkout, I expect it to find the
rule, fix the bug and verify the result without stopping to ask me
whether I meant it. If we haven't settled what the countdown means,
*then* I want the question.

### What I'm responsible for

On a particularly busy day I might have fifty or a hundred pull
requests across my projects.
I don't intend to make a hundred individual acceptance decisions.

If one agent implements the price guarantee, I want to be able to
trust another to decide whether the work meets our standards. We
agreed on $80. How much did checkout actually ask the payment provider
to charge? If the answer is $100, the agent doesn't need my help to
reject the change. If the evidence is there and the work meets all
the agreed requirements, I want it to be able to accept it, too.

I'm still responsible for deciding which calls to delegate. I might
want to review a change myself, and accepting it doesn't automatically
mean we're ready to ship it.

Increasingly, I think my main job is to work with my agents on the
project itself so the next task takes less work to specify and less
work to accept.

That's why I still care how the procedure reads. The next reader is
probably another agent. Suppose we extend the guarantee to fifteen
minutes. I want to be able to say just that. The agent should be able
to find the rule, preserve our decision about the lock and run the
same checks against the new deadline without asking me to reconstruct
the whole argument.

### Code as precedent

I can spend an hour explaining my engineering preferences to an agent.
The next agent may never see a word of that conversation. But if the
first one writes a thousand lines of code, those lines can teach my
preferences to dozens of other agents before the week is out. Or
teach them the exact opposite.

**The codebase itself is context.** Whoever accepts a change helps
decide what that context will say. I want the agent accepting a pull
request to understand our standards just as well as the one writing it.

Suppose I ask for a subtotal on a receipt. In one version of the
project, every amount on the receipt goes through the same money
formatter. In another, each amount has a little arithmetic next to it
to get the rounding right. Same agent, same request, same instructions.
I wouldn't bet on getting the same code back.

On a project I'd worked on for years, I'd probably have remembered
the formatter. Even if I didn't, at the pace we worked I'd likely
have come across it before writing my own. And if I missed it,
somebody in review would probably ask, “Didn't we solve this for
invoices last Tuesday?”

Now I can have one agent write the change and another review it
without either of them having been around last Tuesday. I used to take
for granted that **somebody in the room would remember**.

I bring my engineering preferences to every project. **The agents and
I develop the project's own standards together.** My skills can tell
an agent to look for an existing rounding rule. Only the project can
tell it that receipts and invoices have to agree down to the cent,
and why the accounting export must preserve the exact amount instead.

I'd rather the agent find last Tuesday's solution in the first example
it reads than have to rely on a reviewer to remember it.

What I like about deep modules in *A Philosophy of Software Design*
is how little a caller needs to know to use them. Working with agents
has made me care about an earlier question. If all I gave the agent
was the phrase “price guarantee,” would it ever find the interface
I'm so proud of?

### Engineering the environment

One of my favorite memories of frontend development is having my
editor on the left half of the screen and the browser on the right.
I'd change something on the left and watch the page change on the
right, all by itself. I loved that feeling. It was like reaching
into the running application and moving things around with my hands.

The first time I used Clojure's REPL, I had that feeling again.
Only now I could do it with the insides of a program.

I want coding agents to have something as close to that experience
as possible. **An agent needs a way to ask the running system questions
nobody thought to encode in a test.**
And when the answer suggests a better question, I want the agent to
be able to try it right there, with the interesting state still intact.

That's what an Agent Harness is for. But even a perfect harness can
only tell the agent what the application *does*. Where does it find
out what the application *ought to do*?

These days I make very few changes to my projects by hand. **I want
the agents to build the development environment for each other and
for me.**

Suppose one agent builds a way to pause checkout and let the countdown
run out. Another adds a pointer in `AGENTS.md` to the UX guidelines
that explain why the customer still gets the $80 price. Both have
improved the development environment.

Now a third agent can start with the words “price guarantee,” find
the rule and repeat the experiment. It can show me when the customer
clicked Buy, when the request completed and how much we asked the
payment provider to charge. I can judge the result at a glance.

I want whoever changes checkout next to keep that experiment working.
That's how trust builds up over time. One agent can check another's
work without starting from scratch, and I can understand the result
without reading either agent's entire session.

### The cost of orchestration

If I trust an agent to design a payment system, why am I sitting
here telling it how many subagents to use?

In one experiment, a strong model directed cheaper workers and never
wrote code itself. I spent far too much time watching work travel back
and forth. For a while I went to the other extreme and banned subagents
altogether.

In both cases I'd decided how to divide up the work before the agent
had even seen the problem. Halfway through investigating a checkout
bug, the agent might realize it needs someone to trace retries through
the payment provider's SDK. I'd happily pay for that investigation.
I'm less interested in paying three agents to explain the same three
lines of code to one another.

My usual starting point is still no subagents. Increasingly, though,
I give the lead agent the tools, a little guidance and the freedom
to organize the work as it sees fit. Whether to delegate, to whom,
how much and when to stop are all engineering decisions. That's part
of the judgment I want VV Skills and VV OpenCode to support.

If the project requires an independent review, I expect one. If the
agent delegates, I expect it to inspect the result. **Deciding how
to do the work is part of the work I'm delegating.**

### Strong opinions. Narrow interventions.

I don't want to babysit agents. I also don't want to give them free
rein over my repositories. In my experience, if all I ask of each
change is that it works, I can end up with a codebase full of perfectly
functional AI slop that nobody wants to maintain.

Suppose the agent finds twelve other checkout procedures that all
check the deadline too late. I'd be annoyed if it copied the mistake
for consistency. I'd also be annoyed if a request to fix one checkout
flow turned into an unannounced rewrite of the other twelve.

I want the agent to know the difference between a habit and a decision
we've made, and between a decision it's free to make and one it isn't.
It can change its mind about how to handle the lock. It can't decide
that nine minutes and fifty-eight seconds is close enough to ten.

Sometimes I'm the one suggesting the bad idea. I want the agent to
push back and explain what would break. If another agent proposed it,
I expect exactly the same response. And if the only objection to a
perfectly good change is that I'd have written it differently, quoting
this essay is a lousy reason to block it.

### An antifragile engineering process

I can imagine a week in which we ship a hundred changes, every one
of them correct, and by Friday the project is harder to work on than
it was on Monday. I'd consider that a bad week.

I'd rather spend an afternoon with an agent looking back over that
week than spend it writing more elaborate specs for the next one.
Where did we keep getting stuck? Which decisions did I have to make
twice? What did we ship that we still have trouble verifying?

Antifragility is one of the most important ideas I've taken from Taleb.
It has a great deal to do with how I organize my life, and increasingly
with how I organize the work I do with agents.

I don't particularly want my payment system to be antifragile. I want
it to be boringly reliable. I'd like the engineering process that
produces it to be antifragile.

Suppose an agent introduces a bug because two functions with nearly
identical names implement subtly different business rules.

We can fix the bug. We can also add a regression test that catches the
same mistake next time.

But suppose we discover that the two functions should never have
accepted interchangeable arguments in the first place. We change
their signatures and now the compiler rejects the mistake. It rejects
it in code we haven't written yet, too.

**I'd much rather eliminate the possibility of a failure than become
exceptionally good at detecting it.**

I want every bug we find to leave the repository a little better than
it was before we found it. Ideally, a whole family of mistakes becomes
impossible, or at least considerably harder to make. Sometimes the most
useful thing to come out of an investigation is a tool that makes the
next investigation take five minutes instead of an afternoon.

There's an obvious qualification. A production outage that bankrupts
the company is a rather expensive way to improve your type system.
The ability to benefit from mistakes depends on being able to survive
them.

That's one reason I care so much about isolated environments, inexpensive
experiments, fast feedback and reversible changes. I'd like my agents to
make a great many interesting mistakes under conditions where we can
afford them. I'd much rather pay for those discoveries myself than have
my customers finance my education.

Some of the most valuable improvements have very little to do with the
type system.

The test for the slow checkout can protect us against that particular
bug. The product decision behind it goes further: customers shouldn't
lose the price because we kept them waiting. A month later, an agent
working on automatic retries can recognize that the same decision
applies when the first attempt fails and the retry arrives too late.
Nobody had to anticipate that particular failure to get the next
purchase right.

**If the tenth occurrence of a problem requires exactly the same human
intervention as the first, the project hasn't learned anything.**

That's the system I want to build with my agents. Day to day, we
change the product. Week by week, we change how we work on it. Each
release should leave all of us better equipped to judge the next one.

I don't know how much of the advice in the first five chapters will
survive better models. Some of it may already be obsolete. An agent
can follow a call through twenty files without losing the thread.
It can also spread a bad decision through those twenty files before
I've finished reading the first one. I care more than ever about
making it clear which decisions matter and why.

On Friday afternoon the agent may understand the payment system
better than I do. I'm still the one afraid of what happens if we
ship it. **I don't have to be the best programmer in the room to be
the one who says, “That's not good enough.”** The most valuable work
I can do is help build a system in which, next time, the agent says
it before I do.

## Why I built VV Skills

I didn't build VV Skills because I thought language models needed another
explanation of what a function is, or because I believed I could make a
frontier model fundamentally more intelligent with a collection of
Markdown files.

I built them because I have opinions about software.

I've spent years developing those opinions, changing some of them,
abandoning others and discovering which ones I'm willing to defend.
I want the agents working on my projects to understand them. I want
those agents to disagree with me when they have good reasons.

I don't want to explain those opinions from scratch every time I
start a project, join an existing one or open a new session. I want
to be able to take my engineering standards with me and get consistent
decisions from different agents working under the same constraints.

I expect these choices to help agents make fewer mistakes, finish
sooner and spend fewer tokens. That's my engineering judgment, not
a result I've established. I don't claim my preferences are the best
ones for everybody. Two solutions can pass every test on Friday and
leave me with very different projects to work on by the end of the
following month. I care which one I get even if the agent could have
produced either one without my help.

The four skills I care about most form a loop. `vv-codebase-design`
influences the code the next agent will find. `vv-setup-project` makes
the system available for that agent to explore. `vv-verification`
helps decide which properties to protect and how. `vv-improve-context`
checks whether our instructions and examples still point people to
code and tools that work. You can start anywhere. Nobody has to perform four
rituals to fix a bug.

The long-term ambition is a software factory. I'd like to describe
an outcome, answer the few questions that materially change it and
reserve my attention for the decisions I still want to make myself.
I want the system to do the engineering, review the work, judge the
result against our standards and improve the conditions under which
it does the next job.

I'm describing an ambition, not a feature you get by installing VV.

The first agent may learn my preferences from a skill. The next one
should be able to learn some of them from the code itself.

That's what I mean when I say that today's code is tomorrow's example.
