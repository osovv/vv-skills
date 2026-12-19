# Product principles

## Build for my own work

I start with decisions I keep making on real projects. A report from another engineer can change my mind about a default. I don't want to offer every methodology as a setting.

## Strong opinions. Narrow interventions.

I want VV Skills to be opinionated wherever there's room for engineering judgment and to respect decisions the project has already made. Twelve copies of a workaround tell me it's common. They don't tell me the team chose it.

## Meet the project where it is

An agent should be able to improve a change in an unfamiliar codebase without first reorganizing it. If the team already keeps its review rules in a contributor guide, use that guide. A missing `REVIEW.md` alone is no reason to create one.

## Today's code is tomorrow's example

When two solutions work, I ask which one I'd rather see the next agent copy. If every caller has to remember the same three steps in the right order, I'd rather give them one operation that gets the order right.

## Make the skill unnecessary

If a skill keeps catching the same mistake, I want to know what would prevent it. Once the project can reject that mistake on its own, retire the reminder.

## Challenge me

If I suggest a bad design, show me the change that will make me regret it. If an agent departs from a preference of mine, I want to hear what we gain and what could go wrong. Taste alone doesn't make a change defective.

## Question the product decision

A feature can work exactly as requested and make the product worse. If a shortcut for occasional users adds a step to everyone's daily work, I want to discuss that trade-off before we build it.

## Keep the judgment portable

I want to carry the same standards across languages, models and tools. What matters to me is that an agent can check whether a failed write left partial data behind. How it does that should depend on the system in front of it.

[Why I build VV Skills](positioning.md)
