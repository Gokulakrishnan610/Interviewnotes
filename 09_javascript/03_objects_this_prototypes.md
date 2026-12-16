# 03 – Objects, this and Prototypes

### 1. What is `this` in JavaScript?
The object the function is working on. It is decided by **how the function is called**, not where it is written (except for arrow functions).

| How the function is called | `this` is |
|---|---|
| `obj.method()` | `obj` |
| Plain call `fn()` | `undefined` in strict mode, the global object otherwise |
| `new Fn()` | The new object being created |
| `fn.call(x)`, `fn.apply(x)`, `fn.bind(x)` | `x` |
| Arrow function | `this` of the code around it |
| DOM event handler (normal function) | The element |

### 2. Why does `this` get "lost"?
When a method is passed somewhere as a plain function, for example `setTimeout(obj.method)` or `button.onclick = obj.method`, it is later called without `obj.` in front, so `this` is no longer `obj`. Fix it with `obj.method.bind(obj)` or an arrow function: `() => obj.method()`.

### 3. What is a prototype?
Every object has a hidden link to another object called its **prototype**. If a property is not found on the object, JavaScript looks for it on the prototype. That is how arrays get `map` and `push`: they live on `Array.prototype`, shared by all arrays.

### 4. What is the prototype chain?
The lookup goes object → its prototype → that prototype's prototype → … → `Object.prototype` → `null`. The first match is used; if nothing matches, the result is `undefined`.

### 5. What is prototypal inheritance?
Objects inherit directly from other objects through the prototype link, instead of from classes. `Object.create(parent)` makes a new object whose prototype is `parent`.

### 6. Are JavaScript classes real classes?
Classes (ES6) are **cleaner syntax over prototypes**. `class Dog extends Animal` still sets up prototype links underneath. Methods written in a class are stored on the prototype, shared by every instance.

### 7. What does the `new` keyword do?
1. Creates an empty object.
2. Sets its prototype to the constructor's `prototype`.
3. Runs the constructor with `this` pointing to the new object.
4. Returns the new object (unless the constructor returns a different object).

### 8. What are the ways to create an object?
An object literal `{}`, `new` with a constructor function or class, `Object.create(proto)`, or a factory function that returns an object.

### 9. Shallow copy vs deep copy?
- **Shallow copy** copies only the top level; nested objects are still **shared**. Examples: `{ ...obj }`, `Object.assign({}, obj)`, `[...arr]`.
- **Deep copy** copies every level, so nothing is shared. Use `structuredClone(obj)`.
- `JSON.parse(JSON.stringify(obj))` is an old way; it loses functions, `undefined` and dates.

### 10. Object.freeze vs Object.seal?

| | Add properties | Delete properties | Change values |
|---|---|---|---|
| `Object.freeze` | No | No | No |
| `Object.seal` | No | No | Yes |
| `Object.preventExtensions` | No | Yes | Yes |

All three are **shallow**: nested objects can still change.

### 11. What is destructuring?
Taking values out of arrays or objects into variables in one line: `const { name, age } = user;` and `const [first, second] = list;`. React uses it everywhere, for example `const [count, setCount] = useState(0)`.

### 12. What is optional chaining `?.`?
It reads a nested property safely: `user?.address?.city` returns `undefined` instead of throwing an error if `user` or `address` is null or undefined.

### 13. `??` vs `||`?
- `a || b` returns `b` when `a` is **any falsy value** (`0`, `""` and `false` included).
- `a ?? b` returns `b` only when `a` is **`null` or `undefined`**.

So `count ?? 10` keeps a real `0`, but `count || 10` turns `0` into `10`.

### 14. How do you check if a property exists in an object?
`"key" in obj` (also looks at the prototype chain), or `Object.hasOwn(obj, "key")` (own properties only). Checking `obj.key !== undefined` fails when the value is really `undefined`.

### 15. How do you loop over an object?
`for...in` (includes inherited properties), or `Object.keys`, `Object.values` and `Object.entries` (own properties only, return arrays you can `map`).

### 16. What are getters and setters?
Methods that look like properties. A getter runs when the property is read (`get fullName()`), a setter runs when it is assigned. They are useful for computed values and checking input.

### 17. What is encapsulation in JavaScript classes?
Hiding internal data. Fields starting with `#` (`#balance`) are truly private and can only be used inside the class. Before that, closures were the way to hide data.

### 18. What is the difference between `Object` and `Map` keys?
Plain object keys are strings or symbols only. A `Map` can use **any value** as a key (objects, functions), keeps insertion order, and has a `size` property. More in [Modern JS](06_modern_js_and_tools.md).
