# 04 – Asynchronous JavaScript and the Event Loop

### 1. JavaScript is single-threaded. How does it do many things at once?
JavaScript runs **one line at a time on one thread**. Slow work like timers, network requests and file reading is handed to the **browser (Web APIs) or Node.js**, which do it in the background. When the work is done, its callback is put in a queue, and the **event loop** runs it once the main thread is free. So JavaScript never waits; it is notified.

### 2. What is the call stack?
The list of functions currently running. Calling a function pushes it on top; returning pops it off. JavaScript can only run what is on top of the stack. Too deep a recursion overflows it ("Maximum call stack size exceeded").

### 3. What is the event loop?

```mermaid
flowchart LR
    S[Call stack<br/>runs code] -->|setTimeout, fetch, events| W[Web APIs<br/>work in the background]
    W -->|done| M[Task queue<br/>setTimeout, events]
    P[Microtask queue<br/>promise .then, await] -->|1st: all of them| S
    M -->|2nd: one task| S
```

A loop that keeps checking: **is the call stack empty?** If yes, it first runs **all microtasks**, then takes **one task** from the task queue, runs it, and repeats. The browser can repaint the screen between tasks.

### 4. Microtask queue vs task (macrotask) queue?
- **Microtasks:** promise callbacks (`.then`, `.catch`, code after `await`) and `queueMicrotask`. They run **as soon as the current code finishes, all of them**, before anything else.
- **Tasks (macrotasks):** `setTimeout`, `setInterval`, UI events, network callbacks. **One** runs per loop round.

So a resolved promise always runs before a `setTimeout(…, 0)`.

### 5. What does this print?

```js
console.log("A");
setTimeout(() => console.log("B"), 0);
Promise.resolve().then(() => console.log("C"));
console.log("D");
```

**A, D, C, B.** Normal code runs first (A, D), then the microtask (C), then the timer task (B).

### 6. Does `setTimeout(fn, 0)` run immediately?
No. It runs **after** the current code and all microtasks finish, so at the earliest on the next loop round. The delay is a **minimum** wait, not an exact time.

### 7. What is callback hell?
Callbacks nested inside callbacks inside callbacks (each step depends on the previous one). The code drifts to the right, is hard to read, and error handling has to be repeated at every level. Promises and async/await fix this.

### 8. What is a Promise?
An object representing a value that will be available **later**. It is in one of three states:
- **pending:** still working,
- **fulfilled:** finished with a value (`.then` runs),
- **rejected:** failed with an error (`.catch` runs).

Once fulfilled or rejected it is **settled** and never changes again.

### 9. What is promise chaining?
Each `.then` returns a new promise, so you can write steps one after another: `fetch(url).then(r => r.json()).then(data => show(data)).catch(handleError)`. One `.catch` at the end handles an error from any step.

### 10. Promise.all vs allSettled vs race vs any?

| Method | Waits for | Result |
|---|---|---|
| `Promise.all` | All to succeed | Array of values; **fails fast** if any one fails |
| `Promise.allSettled` | All to finish | Array of `{status, value or reason}`; never fails |
| `Promise.race` | The **first to settle** | That one's value or error |
| `Promise.any` | The **first to succeed** | That value; fails only if all fail |

### 11. What is async/await?
Cleaner syntax for promises. An `async` function **always returns a promise**. `await` pauses **that function only** (not the whole program) until the promise settles, then gives its value. The code reads top to bottom like normal code.

### 12. How do you handle errors with async/await?
Wrap the `await` in `try { … } catch (e) { … }`. A rejected promise that is awaited throws, just like a normal error.

### 13. How do you run two awaits in parallel?
`await a(); await b();` runs them **one after the other**. To run both at the same time, start both and wait together: `const [x, y] = await Promise.all([a(), b()]);`.

### 14. What happens to an unhandled promise rejection?
The browser logs an "Uncaught (in promise)" error, and Node.js may stop the process. Always end a chain with `.catch` or use `try/catch`.

### 15. What is debouncing?
Running a function only **after the user stops** triggering it for some time. Example: search-as-you-type calls the API 300 ms after the last keystroke, not on every key.

### 16. What is throttling?
Running a function **at most once per time interval**, no matter how often it is triggered. Example: handling scroll or resize events once every 200 ms.

**Debounce vs throttle:** debounce waits for a pause; throttle runs at a steady rate during the activity.

### 17. Synchronous vs asynchronous code?
Synchronous code runs line by line; each line waits for the previous one. Asynchronous code starts a task and moves on; the result is handled later by a callback, promise or `await`.

### 18. What are Web Workers?
A way to run JavaScript on a **separate background thread**, for heavy calculations that would otherwise freeze the page. Workers can't touch the DOM; they talk to the page with messages.

### 19. How do you cancel a fetch request?
With an `AbortController`: pass `controller.signal` to `fetch`, then call `controller.abort()`. React apps do this in an effect's cleanup when the component unmounts.
