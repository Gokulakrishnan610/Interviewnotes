# 01 – JavaScript Basics

### 1. What is JavaScript?
A programming language that makes web pages interactive. It runs in every browser, and with **Node.js** it also runs on servers. It is **dynamically typed** (a variable can hold any type), **single-threaded**, and supports both object-oriented and functional styles.

### 2. Is JavaScript compiled or interpreted?
Both. Modern engines (V8 in Chrome and Node.js, SpiderMonkey in Firefox) first interpret the code, then **JIT-compile** (just-in-time) the parts that run often into fast machine code.

### 3. What is the difference between JavaScript and Java?
They are unrelated languages with a similar name. Java is statically typed, compiled to bytecode and class-based. JavaScript is dynamically typed, runs in the browser and is prototype-based.

### 4. What is ECMAScript? What is ES6?
**ECMAScript** is the official standard that JavaScript follows. **ES6** (ES2015) was the big update that added `let`/`const`, arrow functions, classes, template strings, destructuring, spread/rest, promises, modules, `Map` and `Set`. Since then a smaller version comes out every year.

### 5. What are the data types in JavaScript?
**Seven primitive types:** `string`, `number`, `bigint`, `boolean`, `undefined`, `null`, `symbol`.
**One non-primitive type:** `object` (arrays, functions, dates and plain objects are all objects).

### 6. Primitive vs reference types?
- **Primitives** are stored as values and copied by value. Changing the copy does not change the original.
- **Objects** are stored by reference. Copying a variable copies the reference, so both variables point to the **same** object.

```js
let a = { n: 1 };
let b = a;      // same object
b.n = 2;        // a.n is now 2 too
```

### 7. var vs let vs const?

| | `var` | `let` | `const` |
|---|---|---|---|
| Scope | Function | Block `{ }` | Block `{ }` |
| Re-declare in the same scope | Yes | No | No |
| Re-assign | Yes | Yes | **No** |
| Hoisted | Yes, set to `undefined` | Yes, but in the TDZ | Yes, but in the TDZ |

Use `const` by default, `let` when the value must change, and avoid `var`.

### 8. Can you change an object declared with const?
Yes, its **contents**. `const` only stops you from pointing the variable at something else. `const user = {}; user.name = "GK";` works; `user = {}` throws an error.

### 9. What is hoisting?
Before the code runs, JavaScript moves **declarations** to the top of their scope.
- `var` is hoisted and set to `undefined`, so using it early gives `undefined`.
- Function declarations are hoisted **with their body**, so you can call them before the line they are written on.
- `let`, `const` and `class` are hoisted but **not initialised**, so using them early throws a `ReferenceError`.

### 10. What is the Temporal Dead Zone (TDZ)?
The time between the start of a block and the line where a `let`/`const` variable is declared. Touching the variable in that time throws a `ReferenceError`. It exists to catch "used before declared" bugs.

### 11. == vs ===?
- `==` (loose equality) **converts types** first, then compares: `"5" == 5` is `true`.
- `===` (strict equality) compares **type and value**, no conversion: `"5" === 5` is `false`.

Always use `===`, unless you mean `x == null`, which checks for both `null` and `undefined`.

### 12. null vs undefined?
- `undefined`: a variable was declared but **never given a value** (also a missing function argument or object property).
- `null`: **deliberately empty**, set by the programmer.

`null == undefined` is `true`; `null === undefined` is `false`.

### 13. Why is `typeof null` "object"?
It is a bug from the first version of JavaScript that was never fixed, because fixing it would break old websites. To check for null, use `x === null`.

### 14. What is NaN?
"Not a Number": the result of a failed number operation, like `"abc" * 2`. Its type is still `number`. NaN is the only value **not equal to itself** (`NaN === NaN` is `false`), so check it with `Number.isNaN(x)`.

### 15. What are truthy and falsy values?
In an `if` or a `&&`/`||`, every value acts as true or false.
**Falsy values (only these):** `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`.
**Everything else is truthy**, including `"0"`, `"false"`, `[]` and `{}`.

### 16. What is type coercion?
JavaScript automatically converting a value from one type to another.
- `"5" + 1` gives `"51"`: `+` with a string joins text.
- `"5" - 1` gives `4`: `-` only works with numbers, so the string becomes a number.

Implicit coercion causes bugs, so convert on purpose with `Number()`, `String()` or `Boolean()`.

### 17. What is the difference between a statement and an expression?
An **expression** produces a value (`2 + 3`, `x > 1`, a function call). A **statement** performs an action (`if`, `for`, a variable declaration). This matters in React: inside JSX `{ }` you can only use expressions, so you write a ternary instead of an `if`.

### 18. What is "use strict"?
Strict mode turns silent mistakes into errors. For example, assigning to an undeclared variable throws instead of creating a global, and `this` in a plain function call is `undefined` instead of the global object. ES modules and classes are strict automatically.

### 19. What are template literals?
Strings in backticks that allow `${}` for values and can span many lines: `` `Hello ${name}` ``.

### 20. What is the difference between `undefined` and "not defined"?
`undefined` is a value: the variable exists but has no value. "Not defined" is a `ReferenceError`: the variable was **never declared** anywhere.
