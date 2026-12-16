# 07 – JavaScript Rapid Fire (70 questions)

## Basics
1. **JavaScript?** A dynamically typed, single-threaded language for the web and servers (Node.js).
2. **ECMAScript?** The standard JavaScript follows.
3. **ES6 main features?** let/const, arrow functions, classes, modules, promises, destructuring, spread.
4. **Primitive types?** string, number, bigint, boolean, undefined, null, symbol.
5. **Non-primitive type?** object (arrays and functions are objects).
6. **var vs let?** Function scope vs block scope.
7. **let vs const?** const can't be re-assigned.
8. **Hoisting?** Declarations are moved to the top of their scope before code runs.
9. **TDZ?** let/const exist but can't be used before their declaration line.
10. **== vs ===?** Loose (converts types) vs strict (no conversion).
11. **null vs undefined?** Deliberately empty vs never assigned.
12. **typeof null?** "object", an old bug.
13. **typeof NaN?** "number".
14. **NaN === NaN?** false; use Number.isNaN.
15. **Falsy values?** false, 0, -0, 0n, "", null, undefined, NaN.
16. **Is [] truthy?** Yes, every object is truthy.
17. **"5" + 1?** "51".
18. **"5" - 1?** 4.
19. **Strict mode?** Turns silent mistakes into errors.
20. **Template literal?** Backtick string with `${}`.

## Functions and objects
21. **Scope types?** Global, function, block.
22. **Lexical scope?** Access is decided by where code is written.
23. **Closure?** A function plus the variables it remembers from where it was made.
24. **Closure use?** Private data, counters, debounce, React handlers.
25. **Higher-order function?** Takes or returns a function.
26. **Callback?** A function passed to be called later.
27. **Arrow vs normal function?** Arrow has no own this, arguments or new.
28. **IIFE?** A function that runs right after it is defined.
29. **call vs apply?** Arguments one by one vs as an array.
30. **bind?** Returns a new function with this fixed.
31. **Currying?** f(a, b) becomes f(a)(b).
32. **Pure function?** Same input, same output, no side effects.
33. **this in a method?** The object before the dot.
34. **this in an arrow function?** this of the surrounding code.
35. **Prototype?** The object another object inherits from.
36. **Prototype chain?** Lookup goes up through prototypes until null.
37. **Are classes real?** Syntax over prototypes.
38. **Shallow vs deep copy?** Top level only vs every level.
39. **Deep copy method?** structuredClone.
40. **freeze vs seal?** Nothing can change vs values can still change.
41. **Optional chaining?** a?.b returns undefined instead of throwing.
42. **?? vs ||?** ?? only replaces null and undefined.
43. **Destructuring?** Unpacking arrays or objects into variables.
44. **Spread vs rest?** Expands values vs collects them.

## Async and the browser
45. **Is JS single-threaded?** Yes; the browser or Node does slow work in the background.
46. **Event loop?** Runs queued callbacks when the call stack is empty.
47. **Microtasks?** Promise callbacks; they run before timers.
48. **Macrotasks?** setTimeout, events; one per loop round.
49. **Order of log, timeout, promise?** Sync code, then the promise, then the timeout.
50. **Promise states?** Pending, fulfilled, rejected.
51. **Promise.all fails when?** As soon as any promise fails.
52. **Promise.allSettled?** Waits for all, never fails.
53. **async function returns?** Always a promise.
54. **await blocks what?** Only its own async function.
55. **Debounce?** Run after the activity stops.
56. **Throttle?** Run at most once per interval.
57. **DOM?** The page as a tree of objects.
58. **Event bubbling?** Events travel up from the target to its parents.
59. **Event delegation?** One listener on the parent for all children.
60. **preventDefault?** Stops the browser's default action.
61. **stopPropagation?** Stops bubbling.
62. **localStorage vs sessionStorage?** Stays forever vs cleared when the tab closes.
63. **Cookie sent to the server?** Yes, with every request to that site.
64. **defer vs async?** Run after parsing in order vs run as soon as downloaded.
65. **Reflow?** Recalculating layout; expensive.

## Modern JS
66. **map vs forEach?** Returns a new array vs returns nothing.
67. **Remove duplicates?** [...new Set(arr)].
68. **Map vs Object?** Any key type, ordered, has size.
69. **Garbage collection?** Mark and sweep from the roots.
70. **Babel?** Transpiles new JS and JSX to older JS.
