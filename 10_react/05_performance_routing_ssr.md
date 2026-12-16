# 05 – Performance, Routing, SSR and Testing

## Performance

### 1. How do you optimise a React app's performance?
1. **Measure first** with React DevTools Profiler and the browser's Lighthouse.
2. **Avoid unneeded re-renders:** keep state close to where it is used; use `React.memo`, `useMemo`, `useCallback` where they help.
3. **Load less code:** code splitting with `React.lazy` and dynamic `import()`.
4. **Long lists:** virtualise them (render only visible rows).
5. **Stable keys** in lists.
6. **Debounce** fast inputs like search.
7. **Optimise images** (right size, lazy loading).
8. Use `useTransition` for slow, non-urgent updates.

### 2. What is list virtualisation (windowing)?
Rendering **only the rows visible on screen** (plus a few extra) instead of all 10,000. As the user scrolls, rows are reused. Libraries: `react-window`, `react-virtuoso`, TanStack Virtual.

### 3. What is code splitting?
Splitting the JavaScript bundle into chunks loaded **only when needed**, usually per page or route, with `React.lazy`. The first load becomes smaller and faster.

### 4. What is the React Compiler?
A build-time tool from the React team that **adds memoisation automatically**, so you need far fewer manual `useMemo`, `useCallback` and `React.memo` calls. It requires code that follows the rules of React (pure components, rules of hooks).

## Routing

### 5. What is React Router?
The most used routing library for React SPAs. It shows different components for different URLs **without reloading the page**, using the browser's History API.

### 6. Client-side routing vs server-side routing?
- **Server-side:** every link click asks the server for a **new HTML page** (full reload).
- **Client-side:** JavaScript **changes the URL and swaps the components** on the page; the server is only asked for data.

### 7. What is a protected (private) route?
A route only logged-in users can open. A wrapper component checks if the user is authenticated: if yes it shows the page, if not it **redirects to the login page** (`<Navigate to="/login" />`). The server must still check permissions; the client check is only for the user experience.

### 8. Link vs a normal `<a>` tag?
`<Link>` changes the page **client-side without a reload**, keeping the app state. A plain `<a href>` reloads the whole app.

### 9. What are dynamic routes?
Routes with variable parts, like `/users/:id`. The component reads the value with `useParams()`.

## Rendering strategies

### 10. CSR vs SSR vs SSG?

| | Client-side rendering (CSR) | Server-side rendering (SSR) | Static site generation (SSG) |
|---|---|---|---|
| HTML is built | In the **browser** | On the **server, per request** | At **build time**, once |
| First view | Slower (blank until JS loads) | Fast | Fastest (from a CDN) |
| SEO | Weaker | Good | Good |
| Good for | Dashboards, apps behind login | Pages with fresh, per-user data | Blogs, docs, marketing pages |

### 11. What is hydration?
After server-rendered HTML arrives, React **attaches event handlers and state** to that existing HTML instead of rebuilding it, making the static page interactive. A **hydration mismatch** happens when the server and client render different output (for example using `Date.now()` or `window` during render).

### 12. What is Next.js?
A React **framework** that adds file-based routing, SSR, SSG, API routes, image optimisation and React Server Components. It is the most common way to build production React sites that need SEO.

### 13. What are React Server Components?
Components that run **only on the server**. They can read databases or files directly, and their code is **never sent to the browser**, so the bundle is smaller. They can't use state or effects; interactive parts are marked `"use client"`.

### 14. What is new in React 19?
- **Actions:** async functions for form submits, with built-in pending and error handling (`useActionState`, `useFormStatus`).
- **`useOptimistic`:** show the expected result immediately while the request runs.
- **`use()`:** read a promise or context during render.
- **`ref` as a normal prop** (no more `forwardRef` needed).
- Server Components and Server Actions are stable.

## Testing

### 15. How do you test React components?
- **Unit and component tests** with **Jest** or **Vitest** plus **React Testing Library (RTL)**.
- **End-to-end tests** with **Playwright** or **Cypress**, which drive a real browser.

### 16. What is the idea behind React Testing Library?
**Test what the user sees and does, not the implementation details.** Find elements by role, label or text (`getByRole("button", { name: "Save" })`), simulate clicks and typing, and check the result on screen. Then tests don't break when you refactor the internals.

### 17. What is mocking?
Replacing a real dependency (an API call, a module, a timer) with a **fake** that you control in a test, so the test is fast, reliable and doesn't need a network. Tools: `jest.fn()`, `vi.fn()`, and MSW (Mock Service Worker) for API calls.

## Security

### 18. Is React safe from XSS by default?
Mostly. React **escapes** any value written in JSX as text, so `<p>{userInput}</p>` can't run a script. The risky spots are `dangerouslySetInnerHTML`, `href={userUrl}` with a `javascript:` URL, and third-party scripts.

### 19. How should a React app store auth tokens?
Prefer **HttpOnly, Secure cookies** set by the server, so page scripts can't read them. If you must keep a token in JavaScript, keep a short-lived one **in memory**, not in localStorage.

### 20. Are environment variables in React secret?
No. Variables like `VITE_API_URL` or `REACT_APP_…` are **copied into the JavaScript bundle at build time**, so anyone can read them in the browser. Never put secret keys in a frontend app; keep them on the server.
