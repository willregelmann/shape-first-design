# Shape-First Design

Agent skills for designing elegant software: find the few things a project is made of, then keep the code to them.

Whenever an agent is about to build or change a project, Shape-First Design answers one question: **what's the elegant shape for this, and does it keep it?**

A project's shape is the model a person holds of it: the few things it's made of, each with one idea behind it, and how they meet. The shape is elegant when you'd be comfortable explaining the system to someone who already knows its stack: how its parts meet tells a story, what it does multiplies as its capabilities combine, and nothing in it is homemade where the stack has something familiar. Capable models write excellent functions and still lose the shape: a new type for a case an existing thing already covers, three names for one idea, a new path for a feature two existing ones combine into, a homemade version of what the framework already does. Each change is reasonable on its own, and the code drifts away from anything a person could hold in mind.

So Shape-First Design finds the few things a project is made of with the person who has the idea, for a project that doesn't exist yet or one that already does, and writes what must always hold about them as a map anyone can read without the code. The core of the code takes those things' names and boundaries, so the map and the code are one model. Every change is placed against the map before it's written, every promise it touches gets a check that can fail. When the code fights the map, the map is suspected first, and when the project changes what it is, the map changes first.

If someone who knows the stack and has read only the map can't predict what the code does or where it does it, or agents invent a new kind of thing where one the map already names was the right fit, Shape-First Design has failed at the one thing it exists to do.
