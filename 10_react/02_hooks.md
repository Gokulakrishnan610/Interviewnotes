# 02 – React Hooks

### 1. What are hooks?
Functions starting with `use` that let **function components** use React features: state, side effects, refs, context. They were added in React 16.8 so you no longer need classes.

### 2. Why were hooks introduced?
- Classes were confusing (`this`, binding methods).
- Related logic was split across lifecycle methods (setup in `componentDidMount`, cleanup in `componentWillUnmount`).
- Sharing logic needed wrappers (HOCs, render props) that nested deeply.

Hooks keep related logic together and let you share it with **custom hooks**.

### 3. What are the rules of hooks?
1. Call hooks **only at the top level**: not inside conditions, loops or nested functions.
2. Call hooks **only from function components or custom hooks**, not normal functions.

**Why:** React remembers hooks **by their call order**. If a hook is skipped in one render, every hook after it gets the wrong data.

### 4. What does useState do?
Gives a component a value that **survives re-renders**, and a setter that changes it and triggers a re-render: `const [count, setCount] = useState(0);`.

### 5. Is setState synchronous?
No. Calling the setter **schedules** an update; the variable keeps its old value until the next render. Several updates in the same event are **batched** into one re-render (in React 18 and later, everywhere, including timeouts and promises).

### 6. When should you use a functional update `setCount(c => c + 1)`?
When the new value **depends on the old one**. `setCount(count + 1)` three times in one click adds only 1, because `count` is the same old value each time. `setCount(c => c + 1)` three times adds 3, because each call gets the latest value.

### 7. What is lazy initial state?
Passing a **function** to useState: `useState(() => expensiveCalc())`. The function runs only on the first render, instead of on every render.

### 8. What does useEffect do?
Runs code **after the component renders**, for **side effects**: fetching data, subscriptions, timers, changing the document title, talking to non-React code.

### 9. How does the dependency array work?

| Code | Runs |
|---|---|
| `useEffect(fn)` | After **every** render |
| `useEffect(fn, [])` | **Once**, after the first render |
| `useEffect(fn, [a, b])` | After the first render and whenever `a` or `b` changes |

### 10. What is the cleanup function in useEffect?
The function you **return** from the effect. React runs it **before the effect runs again** and when the component **unmounts**. Use it to clear timers, remove listeners, unsubscribe, and cancel requests, so nothing leaks.

### 11. useEffect vs useLayoutEffect?
- `useEffect` runs **after the browser paints** the screen. Doesn't block the screen; use it for almost everything.
- `useLayoutEffect` runs **after the DOM changes but before the paint**. Use it only when you must measure the DOM and adjust layout without a visible flicker.

### 12. What does useRef do?
Gives a box `{ current: … }` that **keeps its value between renders but does not trigger a re-render** when changed. Two uses:
1. Accessing a **DOM element** directly (focus an input, measure size).
2. Storing a **mutable value** like a timer ID or the previous value.

### 13. useRef vs useState?
Changing state **re-renders** the component; changing `ref.current` does **not**. Use state for anything shown on screen; use a ref for values the UI doesn't depend on.

### 14. What does useMemo do?
**Caches the result of a calculation** between renders, and recalculates only when its dependencies change: `const total = useMemo(() => sum(items), [items]);`. Use it for expensive calculations, or to keep an object's reference stable.

### 15. What does useCallback do?
**Caches a function** between renders, so the same function reference is reused until its dependencies change. Useful when passing a callback to a child wrapped in `React.memo`, or into another hook's dependency array.

### 16. useMemo vs useCallback?
`useMemo` caches a **value** (the result of calling a function). `useCallback` caches the **function itself**. `useCallback(fn, deps)` equals `useMemo(() => fn, deps)`.

### 17. Should you wrap everything in useMemo and useCallback?
No. They have their own cost and make code harder to read. Use them when you **measured** a slowdown, for expensive calculations, or when a stable reference really matters (memoised children, effect dependencies). The React Compiler can now add memoisation automatically.

### 18. What does useContext do?
Reads a value from the nearest **Context Provider** above the component, without passing props through every level. When the context value changes, every component using it re-renders.

### 19. What does useReducer do?
Manages state with a **reducer function** `(state, action) => newState` and a `dispatch(action)` function, like a small Redux. Better than useState when state has **many related fields** or the next state depends on complex rules.

### 20. useState vs useReducer?
useState for simple, independent values. useReducer when updates are complex, many values change together, or you want all update logic in one testable function.

### 21. What is a custom hook?
Your own function starting with `use` that **calls other hooks**, so you can reuse stateful logic across components: `useFetch(url)`, `useDebounce(value)`, `useLocalStorage(key)`. Each component that uses it gets its **own separate state**.

### 22. What does useId do?
Generates a **unique ID** that stays the same on the server and the client, for linking labels and inputs (`htmlFor` and `id`) and for accessibility attributes. Not for list keys.

### 23. What do useTransition and useDeferredValue do?
They mark some updates as **less urgent**, so typing and clicking stay responsive.
- `useTransition`: wrap a slow state update in `startTransition`; you also get an `isPending` flag.
- `useDeferredValue`: get a "lagging" copy of a value; the slow part renders with it later.

### 24. What is useImperativeHandle?
Used with a ref to choose **which methods a child exposes** to its parent (for example only `focus()` and `clear()`), instead of the whole DOM node.
