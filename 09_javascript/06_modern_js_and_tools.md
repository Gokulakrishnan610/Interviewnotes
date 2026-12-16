# 06 – Modern JavaScript and Tooling

### 1. What are ES modules?
Files that share code with `export` and `import`. Each module has its **own scope** (no accidental globals), runs in strict mode, and is loaded once even if imported many times.

### 2. ES modules vs CommonJS?

| | ES modules | CommonJS |
|---|---|---|
| Syntax | `import` / `export` | `require()` / `module.exports` |
| Loading | Analysed before running, can load asynchronously | Synchronous, at run time |
| Where | Browsers and modern Node.js | Older Node.js code |
| Tree shaking | Yes | Hard |

### 3. Named export vs default export?
A file can have **many named exports**, imported with the exact name in braces: `import { add } from "./math"`. It can have **one default export**, imported with any name and no braces: `import Button from "./Button"`.

### 4. map vs forEach?
- `map` **returns a new array** of the results. Use it to transform data.
- `forEach` returns `undefined`. Use it only for side effects like logging.

Neither can be stopped early with `break`; use `for...of`, `some` or `find` for that.

### 5. What do filter, reduce, find and some do?
- `filter`: a new array of the items that pass a test.
- `reduce`: combines all items into **one value** (a sum, an object, a grouped map).
- `find`: the **first item** that passes the test, or `undefined`.
- `some` / `every`: `true` if **any** / **all** items pass.

### 6. Which array methods change the original array?
**Change it:** `push`, `pop`, `shift`, `unshift`, `splice`, `sort`, `reverse`, `fill`.
**Return a new one:** `map`, `filter`, `slice`, `concat`, and the newer `toSorted`, `toReversed`, `toSpliced`, `with`. React state must be updated with the non-changing kind.

### 7. slice vs splice?
`slice(start, end)` **returns a copy** of part of the array and leaves the original alone. `splice(start, count, ...items)` **removes or inserts** items in the original array.

### 8. for...in vs for...of?
`for...in` loops over **keys** (property names) of an object. `for...of` loops over **values** of an iterable (array, string, Map, Set). For arrays, use `for...of`.

### 9. Map vs Object? Set vs Array?
- A **Map** allows keys of any type, remembers insertion order, has `size`, and is faster for frequent adding and removing.
- A **Set** stores **unique** values. `[...new Set(arr)]` removes duplicates from an array.

### 10. WeakMap and WeakSet?
Like Map and Set, but the keys must be objects and are held **weakly**: if nothing else uses the key object, it can be garbage-collected. Used to attach extra data to objects without causing memory leaks.

### 11. What is a Symbol?
A primitive value that is **always unique**. Used as object keys that can't clash with other keys, and for built-in hooks like `Symbol.iterator`.

### 12. What are generators?
Functions written `function*` that can **pause** at `yield` and continue later. Each `next()` call runs until the next `yield`. Used for lazy sequences and custom iterators.

### 13. How does garbage collection work in JavaScript?
Memory is freed automatically. The engine uses **mark and sweep**: starting from the roots (global variables, the current call stack), it marks every object that can still be reached, and frees everything that can't.

### 14. What causes memory leaks in JavaScript?
Things that keep objects reachable by mistake:
- event listeners that are never removed,
- `setInterval` timers never cleared,
- forgotten global variables,
- closures holding large data,
- removed DOM elements still referenced in variables.

In React, effect cleanups exist to stop these.

### 15. What is a polyfill?
Code that adds a **newer feature to an older browser** that lacks it, for example a hand-written `Array.prototype.includes`.

### 16. What is Babel? What is transpiling?
Babel is a **transpiler**: it converts new JavaScript (and JSX) into older JavaScript that every target browser understands. Transpiling means translating source code into source code at the same level.

### 17. What is a bundler?
A tool (Vite, webpack, esbuild, Rollup) that combines many module files into a few optimised files for the browser. Along the way it can minify code, transpile it, split it into chunks, and remove unused code.

### 18. What is tree shaking?
Removing code that is exported but **never imported**, so it doesn't go to the user. It works because ES module imports can be analysed before the code runs.

### 19. What is code splitting?
Breaking the bundle into smaller chunks that load only **when needed**, for example a page's code loads when the user opens that page. Done with dynamic `import()`.

### 20. What is TypeScript and why use it?
JavaScript with **static types**, checked before the code runs, then compiled to plain JavaScript. It catches type mistakes early, gives better editor autocomplete, and makes large codebases easier to change safely.

### 21. What is Node.js?
A runtime that runs JavaScript **outside the browser**, built on Chrome's V8 engine. It has file system and network access instead of the DOM, and handles many connections with non-blocking I/O and an event loop. npm is its package manager.

### 22. What is JSON?
JavaScript Object Notation: a text format for data, used by almost every API. `JSON.stringify(obj)` turns an object into a string; `JSON.parse(text)` turns it back. Keys must use double quotes, and functions and `undefined` can't be stored.
