# 06 – React Scenario Questions

Interviewers describe a problem and ask what is happening and how you would fix it. Answer in three parts: **the cause**, **the fix**, and **how to avoid it**.

### 1. "My useEffect runs in an infinite loop."
**Cause:** the effect **updates state that is in its own dependency array**, or a dependency is an **object or function created fresh every render**, so it "changes" every time.
**Fix:** remove the state from the dependencies (use a functional update `setX(x => ...)`), move the object or function inside the effect, or keep its reference stable with `useMemo` or `useCallback`.

### 2. "My API is called twice when the page loads."
**Cause:** **StrictMode in development** mounts, unmounts and mounts again. It does not happen in production.
**Fix:** keep StrictMode. Add a cleanup that aborts or ignores the first request, or use React Query, which removes duplicate requests.

### 3. "The state value is old inside my setTimeout / setInterval / event listener."
**Cause:** a **stale closure**: the callback was created during an earlier render and remembers that render's state.
**Fix:** use a functional update (`setCount(c => c + 1)`), add the value to the effect's dependencies so the callback is recreated, or keep the latest value in a `useRef`.

### 4. "I called setState and then logged the state, but it shows the old value."
**Cause:** state updates are **scheduled**; the variable in this render never changes. The new value appears in the **next render**.
**Fix:** use the value you just calculated, or react to the change in a `useEffect` that depends on it.

### 5. "The whole page re-renders when I type in one input."
**Cause:** the input's state lives **too high up** (in a big parent or a big Context), so every keystroke re-renders everything below it.
**Fix:** move the state **down** into the component that uses it, split the context, or wrap heavy children in `React.memo`.

### 6. "A list of 10,000 rows is slow."
**Fix:** **virtualise** the list (react-window, TanStack Virtual), paginate or use infinite scroll, use stable keys, and memoise the row component.

### 7. "I updated an array in state but the screen didn't change."
**Cause:** the array was **changed in place** (`push`, `sort`, setting `arr[i]`), so its reference stayed the same and React saw no change.
**Fix:** always create a new array or object: `setItems([...items, x])`, `items.map(...)`, `items.filter(...)`, `{ ...user, name }`.

### 8. "Typing in an input moves the cursor to the end / the input loses focus."
**Cause:** usually a **component defined inside another component**, or a **changing key**, so React creates a brand-new input on every render.
**Fix:** define components at the top level of the file, and use stable keys.

### 9. "Warning: a component is changing an uncontrolled input to be controlled."
**Cause:** the input's `value` started as `undefined` (uncontrolled) and later became a string (controlled).
**Fix:** start the state with a defined value: `useState("")` instead of `useState()`.

### 10. "Two sibling components need to share data."
**Fix:** **lift the state up** to their common parent and pass it down as props. If many distant components need it, use Context or a state library.

### 11. "How would you show a loading spinner and an error message for an API call?"
Keep three pieces of state: `data`, `loading` and `error`. Set loading before the call; on success save the data; on failure save the error; finally set loading to false. Render the spinner, the error or the data depending on them. Or use React Query, which gives `isLoading` and `error` directly.

### 12. "The user leaves the page before the API responds, and I get a warning or wrong data."
**Fix:** cancel the request in the effect's **cleanup** with an `AbortController`, or set an `ignore` flag in the cleanup and skip `setState` when it is set.

### 13. "How would you build a search box that calls the API as the user types?"
Keep the input in state, **debounce** the value (about 300 ms) with a custom `useDebounce` hook, fetch in an effect that depends on the debounced value, and cancel or ignore older requests so results never arrive out of order.

### 14. "How would you structure a large React app?"
Group files **by feature** (`features/orders/`, `features/users/`) rather than by type, with shared UI components in one folder. Keep API calls in a service layer or React Query hooks, keep business logic in custom hooks, use TypeScript, and add lint rules and tests.

### 15. "Our bundle is too big and the first load is slow."
**Fix:** analyse the bundle (for example with a bundle visualiser), **lazy-load routes** and heavy components, remove or replace large libraries, import only what you use, compress images, and consider SSR or SSG for content pages.

### 16. "The screen goes completely white when one widget crashes."
**Cause:** an error while rendering removes the whole React tree.
**Fix:** wrap sections in **error boundaries** so one broken part shows a fallback and the rest of the page keeps working; log the error to a service like Sentry.

### 17. "How do you stop a user from opening the admin page?"
Use a **protected route** that checks the user's role and redirects others. And always enforce the same check **on the server**, because anything in the browser can be bypassed.

### 18. "A modal is cut off by its parent's overflow: hidden."
**Fix:** render it with a **portal** (`createPortal(modal, document.body)`) so it sits outside the clipped parent in the DOM.

### 19. "How do you reset a form when a different user is selected?"
Give the form a **key** equal to the user ID: `<UserForm key={user.id} />`. When the key changes, React creates a fresh form with fresh state.

### 20. "You must explain your React project. What do you say?"
Use this order: **what the app does** and who uses it → **main components and how data flows** → **how state is managed** (local, Context, Redux, React Query) and why → **one hard problem** you solved (performance, auth, a tricky bug) → **what you would improve**. Be ready for follow-ups on every library you mention.
