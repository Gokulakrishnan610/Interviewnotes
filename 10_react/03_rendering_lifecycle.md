# 03 – Rendering and Lifecycle

### 1. What does "render" mean in React?
React **calling your component function** to find out what the UI should look like. A render does not mean the DOM changes: React compares the result with the previous one and updates the DOM only where it differs (the **commit**).

### 2. When does a component re-render?
1. Its **state** changes.
2. Its **parent re-renders** (by default, every child re-renders too, even if its props didn't change).
3. A **context** it uses changes.

Props changing is not a separate cause; props only change when the parent re-renders.

### 3. What are the phases of a component's life?

```mermaid
flowchart LR
    M[Mount<br/>first time on screen] --> U[Update<br/>state, props or context changed]
    U --> U
    U --> X[Unmount<br/>removed from screen]
```

Each update has a **render phase** (call components, compare) and a **commit phase** (change the DOM, then run effects).

### 4. How do class lifecycle methods map to hooks?

| Class method | Hook version |
|---|---|
| `constructor` (set initial state) | `useState(initial)` |
| `componentDidMount` | `useEffect(fn, [])` |
| `componentDidUpdate` | `useEffect(fn, [deps])` |
| `componentWillUnmount` | The cleanup returned from `useEffect` |
| `shouldComponentUpdate` | `React.memo` |
| `getDerivedStateFromProps` | Calculate the value during render |
| `componentDidCatch` | No hook; needs a class (error boundary) |

### 5. What is React.memo?
A wrapper that makes a component **skip re-rendering** when its props are the **same as last time** (shallow comparison). It only helps if the props really stay the same, which is why callbacks passed to it are often wrapped in `useCallback`.

### 6. What is a shallow comparison?
Comparing values one level deep with `Object.is`. Primitives are compared by value; objects, arrays and functions **by reference**. So `{a: 1}` and a new `{a: 1}` count as **different**.

### 7. What is StrictMode?
A development-only wrapper that helps find bugs. It renders components **twice** and runs effects **mount → cleanup → mount** to expose impure rendering and missing cleanups. It does **nothing in production**.

### 8. Why does my API get called twice in development?
Because of **StrictMode**: in development, React mounts, unmounts and mounts again, so the effect runs twice. It happens only in development. The right fix is a proper **cleanup** (ignore or abort the first request), or fetching through a library like React Query, not removing StrictMode.

### 9. What is React Fiber?
React's internal engine since React 16. It breaks rendering into **small units of work** that can be paused, prioritised and resumed. This is what makes concurrent features possible: urgent updates like typing can interrupt slow ones.

### 10. What is concurrent rendering (React 18)?
React can **prepare a new UI in the background** and interrupt that work if something more urgent happens. You opt in with features like `useTransition`, `useDeferredValue` and Suspense. The visible result: the app stays responsive during heavy updates.

### 11. What is automatic batching?
Combining **several state updates into one re-render**. Before React 18 this happened only inside React event handlers; now it also happens in timeouts, promises and native events.

### 12. What is an error boundary?
A component that **catches JavaScript errors in its children while rendering**, and shows a fallback UI instead of a blank screen. It must be a class component with `getDerivedStateFromError` and/or `componentDidCatch` (or use the `react-error-boundary` library).

### 13. What does an error boundary NOT catch?
Errors in **event handlers**, **async code** (timeouts, promises), **server-side rendering**, and errors in the boundary itself. Use `try/catch` for those.

### 14. What is a portal?
A way to render a child **into a different DOM node**, outside the parent's element, with `createPortal(child, document.body)`. Used for modals, tooltips and popups so they aren't clipped by a parent's `overflow` or `z-index`. Events still bubble through the **React** tree, not the DOM tree.

### 15. What is Suspense?
A component that shows a **fallback** (like a spinner) while something inside it is **not ready yet**: lazily loaded code, or data loaded by a Suspense-enabled library. `<Suspense fallback={<Spinner />}><Page /></Suspense>`.

### 16. What is React.lazy?
Loading a component's code **only when it is first rendered**: `const Admin = lazy(() => import("./Admin"));`. It must be wrapped in Suspense. It makes the first page load smaller.

### 17. What is derived state, and why avoid storing it?
A value that can be **calculated from props or other state** (a full name from first and last name, a filtered list). Storing it in its own state means keeping two copies in sync, which causes bugs. Just calculate it during render (with `useMemo` if it is slow).

### 18. What is the difference between the real DOM, virtual DOM and shadow DOM?
- **Real DOM:** the browser's actual page tree.
- **Virtual DOM:** React's JavaScript copy, used to work out changes.
- **Shadow DOM:** a browser feature for **Web Components** that hides a component's internal DOM and CSS from the rest of the page. Unrelated to React.

### 19. How do you force a component to remount?
Change its **`key`**. React treats a new key as a new component, so it throws away the old one with all its state and creates a fresh one. A common trick to reset a form when the selected user changes: `<Form key={userId} />`.
