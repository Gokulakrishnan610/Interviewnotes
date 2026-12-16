# 07 – React Rapid Fire (70 questions)

## Basics
1. **React?** A JavaScript library for building UIs from components.
2. **Library or framework?** Library; Next.js is a framework on top of it.
3. **SPA?** One HTML page, content swapped by JavaScript, no full reloads.
4. **Virtual DOM?** A JavaScript copy of the UI used to find the minimum DOM changes.
5. **Reconciliation?** Comparing the old and new virtual DOM.
6. **Diffing?** The comparison step inside reconciliation.
7. **JSX?** HTML-like syntax compiled to JavaScript function calls.
8. **Who converts JSX?** Babel or the bundler (Vite, esbuild, SWC).
9. **className why?** `class` is a reserved word in JavaScript.
10. **Component?** A function that returns JSX.
11. **Why capital letters for components?** Lowercase tags are treated as HTML.
12. **Props?** Read-only inputs from the parent.
13. **State?** Data a component owns and can change.
14. **One-way data flow?** Data goes down through props; changes go up through callbacks.
15. **Key?** A stable identity for list items.
16. **Index as key problem?** Wrong item reused when the list reorders.
17. **Fragment?** Groups children without an extra DOM element.
18. **Controlled input?** Value comes from React state.
19. **Uncontrolled input?** Value stays in the DOM, read with a ref.
20. **SyntheticEvent?** React's cross-browser event wrapper.
21. **children prop?** Content written between a component's tags.
22. **Why immutable state?** React checks references to detect changes.

## Hooks
23. **Hooks?** Functions that give function components React features.
24. **Rules of hooks?** Top level only; only in components or custom hooks.
25. **Why the rules?** React tracks hooks by call order.
26. **useState?** State that survives re-renders.
27. **Is setState sync?** No, it is scheduled and batched.
28. **Functional update?** setX(prev => …) when the new value depends on the old.
29. **useEffect?** Runs side effects after render.
30. **Empty dependency array?** Runs once after mount.
31. **No dependency array?** Runs after every render.
32. **Cleanup?** Runs before the next effect and on unmount.
33. **useLayoutEffect?** Runs before paint, for measuring layout.
34. **useRef?** A mutable box that doesn't cause re-renders.
35. **useMemo?** Caches a calculated value.
36. **useCallback?** Caches a function reference.
37. **useContext?** Reads the nearest provider's value.
38. **useReducer?** State updated through a reducer and dispatch.
39. **Custom hook?** A reusable function that calls hooks.
40. **useTransition?** Marks an update as non-urgent.

## Rendering
41. **When does a component re-render?** State change, parent re-render, context change.
42. **React.memo?** Skips re-render when props are shallowly equal.
43. **componentDidMount in hooks?** useEffect with [].
44. **componentWillUnmount in hooks?** The effect cleanup.
45. **StrictMode?** Dev-only checks: double render and double effects.
46. **Effect runs twice in dev?** StrictMode; not in production.
47. **Fiber?** React's engine that splits rendering into interruptible work.
48. **Automatic batching?** Many state updates, one re-render (React 18).
49. **Error boundary?** Catches render errors and shows a fallback; class only.
50. **Portal?** Renders into another DOM node, like body.
51. **Suspense?** Shows a fallback while children load.
52. **React.lazy?** Loads a component's code on first use.
53. **Reset a component?** Change its key.

## State, routing, SSR
54. **Lifting state up?** Moving shared state to the common parent.
55. **Prop drilling?** Passing props through components that don't need them.
56. **Context?** Shares a value with a whole subtree.
57. **Context downside?** All consumers re-render on change.
58. **Redux?** One store, actions, pure reducers.
59. **Redux Toolkit?** The modern, low-boilerplate way to write Redux.
60. **React Query?** Caching and syncing server data.
61. **HOC?** A function that takes a component and returns a new one.
62. **React Router?** Client-side routing for SPAs.
63. **Protected route?** Redirects users who aren't allowed.
64. **CSR vs SSR?** HTML built in the browser vs on the server.
65. **SSG?** HTML built once at build time.
66. **Hydration?** Making server HTML interactive on the client.
67. **Next.js?** A React framework with routing, SSR and SSG.
68. **Server Components?** Run only on the server; no code sent to the browser.
69. **Testing library?** Jest or Vitest with React Testing Library.
70. **Env variables secret?** No, they are visible in the bundle.
