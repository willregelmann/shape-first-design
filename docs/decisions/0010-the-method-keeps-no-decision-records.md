# The method keeps no decision records: a project keeps its own reasons

## Context and Problem Statement

[0002](0002-the-map-is-made-of-its-layers-and-decisions.md) and [0008](0008-invariant-is-a-primitive.md) made Decision a primitive of the method, so every mapped project got `docs/decisions/` with MADR records, a conventions record and a template, and both skills wrote and checked records. MADR already defines records, and the method's job is the map: what a project is made of and what must always hold (primitives and capabilities), and where the outside touches it (interfaces). Should the method also own the project's record of why?

## Decision Drivers

* The method should answer what and how, and not take on a format that someone else already defines.
* An owner who wants decision records should be free to adopt them, in whatever format, without the method's conventions.
* Every record was a thing the skills had to write, check and keep from being edited.

## Considered Options

* Keep Decision as a primitive, as before
* Keep the directory and templates, but make records optional
* Drop Decision from the method, and leave a project's reasons to the project

## Decision Outcome

Chosen option: "Drop Decision from the method, and leave a project's reasons to the project", chosen by the user, who said MADR "should not be inherited through this framework" and that decisions answer why, where the method answers what and how.

* [Develop](../capabilities/DEVELOP.md) respects a project's own record of why, if it keeps one: it follows that record's conventions and doesn't rewrite a settled entry.
* [Map](../capabilities/MAP.md) no longer rests its "never quietly" promise on a record. Each map change is listed in the report and lands as its own commit, so the owner reverses it through version control. This replaces the record that [0009](0009-once-mapped-the-map-changes-without-waiting-for-the-owner.md) required for each change.
* The method's primitives are Intent, Primitive, Capability, Interface and Invariant.
* This repository keeps `docs/decisions/` as its own choice, not as part of the method.

### Consequences

* Good, because the method is smaller and no longer teaches a format it doesn't own.
* Good, because an owner who wants records chooses the format and the discipline.
* Bad, because nothing in the method now keeps the options that were turned down, so a later agent can undo a choice without knowing it was weighed, unless the project keeps its own record.

### Confirmation

[Develop](../capabilities/DEVELOP.md) states the respect owed to a project's own record, and [Map](../capabilities/MAP.md) states how a map change stays visible. The `develop-routes-a-map-change` scenario checks that a change outside the map is mapped and reported before it's built.

## More Information

Written on 2026-10-18.
