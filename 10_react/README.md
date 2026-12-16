# React Interview Questions (theory)

The **concept questions** interviewers ask about React: what something is, why it exists, and the difference between two things. Every answer is short and simple, written to be said out loud. Code appears only where a line or two helps.

```mermaid
flowchart LR
    A[Basics<br/>JSX, virtual DOM, props, state] --> B[Hooks<br/>useState, useEffect, ...]
    B --> C[Rendering<br/>lifecycle, re-renders]
    C --> D[State management<br/>Context, Redux]
    D --> E[Performance, routing,<br/>SSR, testing]
    E --> F[Scenario questions]
```

| # | File | What's in it |
|---|---|---|
| 01 | [Basics](01_basics.md) | What React is, virtual DOM, reconciliation, JSX, components, props vs state, keys, controlled inputs |
| 02 | [Hooks](02_hooks.md) | Rules of hooks, useState, useEffect, useRef, useMemo, useCallback, useContext, useReducer, custom hooks |
| 03 | [Rendering and lifecycle](03_rendering_lifecycle.md) | When React re-renders, lifecycle methods vs hooks, StrictMode, Fiber, error boundaries, portals, Suspense |
| 04 | [State management and patterns](04_state_management_patterns.md) | Lifting state, prop drilling, Context, Redux, React Query, HOCs, composition |
| 05 | [Performance, routing, SSR and testing](05_performance_routing_ssr.md) | Memoisation, lazy loading, React Router, CSR vs SSR vs SSG, Next.js, React 19, testing |
| 06 | [Scenario questions](06_scenario_questions.md) | "Why does my effect run twice?", infinite loops, stale state, slow lists, and how to answer |
| 07 | [Rapid-fire revision](07_rapid_fire.md) | 70 one-line answers |

**Before React:** make sure the [JavaScript questions](../09_javascript/README.md) are clear, especially closures, `this`, array methods and promises. Many React questions are JavaScript questions underneath.
