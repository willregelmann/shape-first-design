# Primitive

A thing a project is made of, which would exist in any implementation of it. You'd need the word to explain the project to someone. Its file says what the thing is and what always holds about it.

The primitives are the core of the code. Everything about a thing, how it comes to exist, how it changes, how it ends and what it never does, lives in its primitive, so code that takes their shape gets its structure from them.

Deciding what a project is made of takes judgment. While a project is first mapped, the agent drafts and the project's owner decides, and after that the agent changes the primitives as the project needs. That every primitive meets the same tests is fixed.

## Invariants

- **The core of the code takes the primitives' shape.** The same names, the same boundaries, parts that depend on each other only where their primitives meet, each primitive's rules held inside it, and nothing in the core that the map doesn't name: no new kind of thing where a primitive already fits, and no second name for one. Everything around the core is the builder's choice.
- **Things that differ only in how they came to be or how they're connected are one primitive.** An observation and a belief are both memories. A new primitive is never added where an existing one fits.
- One word that means different things in different parts of a project is two primitives. Each is named, and each says how it relates to the other.
- A primitive is a thing, never a view of one, a field of one, a storage structure, a screen or a person.
- **The primitives and their seams tell the project as a short story.** Each seam, what one primitive is to another, reads as one plain relation, and the story needs no "except".
- It's something a builder recognises, which ordinary types and patterns can carry, never a private abstraction every build has to invent machinery for.
- **A primitive's [invariants](INVARIANT.md) follow from one idea about it, and stay few.** One that needs a long list of unrelated rules is the wrong abstraction.
- Its name is the everyday word a person would use for it, and the code uses that word and no synonym.
