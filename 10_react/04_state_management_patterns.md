# 04 – State Management and Patterns

### 1. What is "lifting state up"?
When two components need the **same data**, move the state to their **closest common parent** and pass it down as props, together with a function to change it. Then both always show the same value.

### 2. What is prop drilling?
Passing props through **many levels of components that don't use them**, only to reach a deep child. It makes code noisy and hard to change. Fixes: **Context**, a state library, or **composition** (passing components as `children`).

### 3. What is the Context API?
A way to make a value **available to every component below a Provider** without passing props manually. You create a context, wrap part of the tree in `<ThemeContext.Provider value={theme}>`, and any child reads it with `useContext(ThemeContext)`.

### 4. When should you use Context?
For data that **many components need and that changes rarely**: theme, logged-in user, language, settings.

### 5. What are the downsides of Context?
**Every component that uses the context re-renders when its value changes**, even if it uses only one field. Putting fast-changing data (like form input) in one big context can slow the app. Split contexts by topic, or use a state library for frequently changing global state.

### 6. What is Redux?
A library that keeps the app's global state in **one central store**. State is changed only by **dispatching actions** to **reducers**, which are pure functions returning the new state. Every change is predictable and can be tracked with Redux DevTools.

```mermaid
flowchart LR
    UI[Component] -->|dispatch action| R[Reducer<br/>state, action → new state]
    R --> S[(Store)]
    S -->|useSelector| UI
```

### 7. What are the three principles of Redux?
1. **Single source of truth:** one store for the whole app's global state.
2. **State is read-only:** the only way to change it is to dispatch an action.
3. **Changes are made with pure functions:** reducers.

### 8. What is Redux Toolkit?
The official, recommended way to write Redux. It removes most boilerplate: `createSlice` makes the reducer and actions together, it lets you write "mutating" code safely (using Immer underneath), and it includes **RTK Query** for API calls.

### 9. What is middleware in Redux?
Code that sits **between dispatching an action and the reducer**, for logging, async work (thunks) or API calls. `redux-thunk` (built into Redux Toolkit) lets you dispatch functions that do async work and then dispatch normal actions.

### 10. Context vs Redux?

| | Context | Redux (Toolkit) |
|---|---|---|
| What it is | A way to **pass** a value down | A full **state management** library |
| Re-renders | Every consumer when the value changes | Only components whose selected data changed |
| Tools | None | DevTools, middleware, time travel debugging |
| Good for | Theme, user, language | Large apps with complex, frequently changing shared state |

### 11. What are lighter alternatives to Redux?
**Zustand** (a small hook-based store), **Jotai** and **Recoil** (atom-based state). Less code than Redux for small and medium apps.

### 12. Server state vs client state?
- **Client state:** belongs to the UI: a modal is open, the selected tab, form input.
- **Server state:** data owned by the backend that you only show a copy of: users, orders. It can go **stale**, needs caching, refetching and loading/error handling.

Use **React Query (TanStack Query)** or RTK Query for server state instead of putting API data in Redux by hand.

### 13. What does React Query give you?
Caching, automatic refetching, loading and error states, retries, pagination, and removing duplicate requests, all from one hook: `useQuery({ queryKey: ["users"], queryFn: fetchUsers })`.

### 14. How do you fetch data in plain React?
In a `useEffect`: set loading, call the API, save the data in state, handle errors, and in the **cleanup** cancel the request (AbortController) or ignore its result, so a late response for an old request can't overwrite newer data.

### 15. What is a race condition in data fetching?
When the user changes something quickly (for example clicks user 1, then user 2), two requests are running. If the **first one returns last**, the screen shows user 1's data for user 2. Fix it with the effect cleanup that ignores or aborts the old request.

### 16. What is a Higher-Order Component (HOC)?
A function that **takes a component and returns a new component** with extra behaviour: `withAuth(Dashboard)`. Used before hooks to share logic; today custom hooks usually replace it.

### 17. What are render props?
A component that receives a **function as a prop** and calls it to decide what to render, giving it some data: `<Mouse render={pos => <Cursor at={pos} />} />`. Another pre-hooks way of sharing logic.

### 18. Composition vs inheritance in React?
React recommends **composition**: building components by putting components inside each other (`children` or component props), not by extending component classes. The React team says they have not found a case where component inheritance is the better choice.

### 19. Presentational vs container components?
- **Presentational:** only show UI from props; no data fetching. Easy to reuse and test.
- **Container:** fetch data and hold state, then pass it to presentational components.

With hooks, the "container" part is often a custom hook instead of a separate component.

### 20. Where should state live?
As **close as possible to where it is used**. Local UI state stays in the component; state shared by siblings goes to their parent; app-wide state goes to Context or a store; server data goes to React Query. Keeping state low means fewer components re-render.
