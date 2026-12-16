# 02 – Functions, Scope and Closures

### 1. What is scope?
Where a variable can be used. JavaScript has:
- **Global scope:** usable everywhere.
- **Function scope:** usable only inside the function (`var`, `let`, `const`).
- **Block scope:** usable only inside `{ }` (`let`, `const` only).

### 2. What is lexical scope?
A function's access to variables is decided by **where it is written** in the code, not where it is called from. An inner function can read the variables of the functions around it.

### 3. What is the scope chain?
When a variable is used, JavaScript looks in the current scope, then the outer one, then the next outer one, up to the global scope. If it is not found anywhere, it throws a `ReferenceError`.

### 4. What is a closure?
A function **together with the variables of the place where it was created**. The inner function keeps those variables alive even after the outer function has finished.

```js
function counter() {
  let count = 0;
  return () => ++count;   // remembers count
}
const next = counter();
next(); next();            // 1, then 2
```

### 5. Where are closures used in real code?
- **Data privacy:** variables that only the returned functions can reach (like private fields).
- **Function factories:** `makeMultiplier(2)` returns a function that doubles.
- **Callbacks and event handlers** that remember values from when they were set up.
- **Debounce and throttle**, which remember their timer.
- **React hooks:** every render's handlers close over that render's state.

### 6. What is a common closure bug with loops?
With `var` there is one shared variable for the whole loop, so every callback sees its final value. `for (var i = 0; i < 3; i++) setTimeout(() => console.log(i))` prints `3 3 3`. With `let`, each loop round gets its own `i`, so it prints `0 1 2`.

### 7. What does "functions are first-class" mean?
Functions are values. You can store them in variables, pass them as arguments, return them from other functions and keep them in arrays or objects.

### 8. What is a higher-order function?
A function that **takes a function** as an argument or **returns a function**. Examples: `map`, `filter`, `reduce`, `setTimeout`, `addEventListener`.

### 9. What is a callback?
A function passed to another function, to be called later: when an event happens, when data arrives, or for each item in an array.

### 10. Function declaration vs function expression?
- **Declaration:** `function add() {}`. Hoisted with its body, so it can be called before it is written.
- **Expression:** `const add = function () {}`. Only the variable is hoisted, so calling it early throws an error.

### 11. Arrow function vs normal function?

| | Normal function | Arrow function |
|---|---|---|
| Own `this` | Yes, decided by how it is called | **No**, uses `this` of the surrounding code |
| `arguments` object | Yes | No (use `...args`) |
| Can be used with `new` | Yes | No |
| Short syntax | No | Yes, with an implicit return |

Arrow functions are good for callbacks. Don't use them as object methods that need `this`.

### 12. What is an IIFE?
An Immediately Invoked Function Expression: a function that runs as soon as it is defined, `(function () { ... })();`. It was used to create a private scope before `let`, `const` and modules existed.

### 13. What are default, rest and spread?
- **Default parameter:** `function greet(name = "Guest")`.
- **Rest** `...` in parameters **collects** many values into an array: `function sum(...nums)`.
- **Spread** `...` in a call or literal **expands** an array or object: `Math.max(...arr)`, `{ ...user, age: 22 }`.

### 14. What do call, apply and bind do?
All three set what `this` is inside a function.
- `call(obj, a, b)`: calls it now, arguments one by one.
- `apply(obj, [a, b])`: calls it now, arguments as an array.
- `bind(obj)`: does **not** call it; returns a **new function** with `this` fixed forever.

### 15. What is currying?
Turning a function of many arguments into a chain of functions that take one argument each: `add(2)(3)` instead of `add(2, 3)`. It lets you pre-fill some arguments and reuse the result.

### 16. What is a pure function?
A function that always returns the **same output for the same input** and has **no side effects**: it doesn't change outside variables, the DOM or a database. Pure functions are easy to test and predict. React reducers must be pure.

### 17. What is a side effect?
Anything a function does besides returning a value: changing a global variable, writing to the DOM, calling an API, logging, setting a timer.

### 18. What is recursion?
A function that calls itself, with a **base case** that stops it. Without a base case it never stops and throws "Maximum call stack size exceeded".

### 19. What is memoization?
Caching a function's results by its input, so the same call is answered from the cache instead of being computed again. It is useful for slow pure functions. React's `useMemo` is the same idea.

### 20. What is the arguments object?
An array-like object with all the arguments passed to a normal function. Arrow functions don't have it; today rest parameters (`...args`) are used instead.
