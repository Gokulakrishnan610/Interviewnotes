# JavaScript Interview Questions (theory)

These are the **"what is…", "why…" and "difference between…"** questions interviewers ask about JavaScript. Each question has a **short, simple answer** you can say out loud. Code appears only where one or two lines make the idea clearer.

```mermaid
flowchart LR
    A[Basics<br/>types, var/let/const] --> B[Functions<br/>scope, closures]
    B --> C[Objects<br/>this, prototypes]
    C --> D[Async<br/>event loop, promises]
    D --> E[Browser<br/>DOM, events, storage]
    E --> F[Modern JS<br/>modules, tools]
```

| # | File | What's in it |
|---|---|---|
| 01 | [Basics](01_basics.md) | What JS is, data types, var vs let vs const, hoisting, == vs ===, null vs undefined, truthy and falsy |
| 02 | [Functions, scope and closures](02_functions_scope_closures.md) | Scope, closures, arrow functions, callbacks, higher-order functions, call/apply/bind, currying |
| 03 | [Objects, this and prototypes](03_objects_this_prototypes.md) | How `this` is decided, prototypes, classes, copying objects, freeze vs seal |
| 04 | [Asynchronous JavaScript](04_async_event_loop.md) | Single thread, event loop, microtasks, callbacks, promises, async/await, debounce and throttle |
| 05 | [Browser, DOM and events](05_browser_dom_events.md) | DOM, event bubbling and delegation, storage, cookies, script loading, rendering |
| 06 | [Modern JavaScript and tooling](06_modern_js_and_tools.md) | Modules, array methods, Map and Set, garbage collection, Babel, bundlers, TypeScript |
| 07 | [Rapid-fire revision](07_rapid_fire.md) | 70 one-line answers |

**How to answer in the interview:** say the one-line definition first, then **why it matters** or a small example. "A closure is a function that remembers the variables of the place it was created" + "that's how a counter keeps its count between calls" is a complete answer.

**Next:** [React interview questions](../10_react/README.md).
