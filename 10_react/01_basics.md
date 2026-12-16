# 01 – React Basics

### 1. What is React?
A JavaScript **library for building user interfaces**, made by Meta. You build the UI from small reusable pieces called **components**, describe what the screen should look like for the current data, and React updates the real page when the data changes.

### 2. Why use React instead of plain JavaScript?
- **Declarative:** you describe *what* the UI should be; React works out *how* to change the DOM.
- **Components:** reusable pieces that keep their own logic and look.
- **Efficient updates** through the virtual DOM.
- A huge ecosystem (routing, state, testing) and React Native for mobile apps.

### 3. Is React a library or a framework?
A **library**: it only handles the view layer. Routing, data fetching and state management come from other libraries you choose. Frameworks built on React, like **Next.js**, add those parts.

### 4. What is a Single Page Application (SPA)?
An app that loads **one HTML page** and then updates the content with JavaScript, without full page reloads when the user navigates. It feels fast, like a desktop app. React apps are usually SPAs.

### 5. What is the virtual DOM?
A lightweight **copy of the UI kept in JavaScript objects**. When state changes, React builds a new virtual DOM, compares it with the previous one, and changes **only the parts of the real DOM that are different**. Changing the real DOM is slow; comparing JavaScript objects is fast.

### 6. What is reconciliation?
The process of **comparing the old and new virtual DOM** and working out the smallest set of real DOM changes. The comparison step is called **diffing**.

### 7. How does React's diffing work?
Two simple rules make it fast:
1. If an element's **type changes** (`<div>` to `<span>`, or `ComponentA` to `ComponentB`), React throws away the old subtree and builds a new one.
2. In **lists**, React uses the **`key`** of each child to match old items with new items.

### 8. What is JSX?
A syntax that lets you write **HTML-like code inside JavaScript**: `<h1>Hello {name}</h1>`. It is not HTML: a tool (Babel, or the bundler) converts each tag into a JavaScript function call that creates an element object. Differences from HTML: `className` instead of `class`, `htmlFor` instead of `for`, camelCase events like `onClick`, and every tag must be closed.

### 9. Can you use React without JSX?
Yes. JSX is only shorthand for calls like `React.createElement("h1", null, "Hello")`. Almost nobody does, because JSX is easier to read.

### 10. What is a component?
A reusable piece of UI. Today it is a **JavaScript function that returns JSX**. Component names must start with a **capital letter**, so React can tell them apart from HTML tags.

### 11. Function components vs class components?
- **Function components** are plain functions and use **hooks** for state and side effects. Shorter, easier to test, and what all new code uses.
- **Class components** extend `React.Component`, keep state in `this.state`, and use lifecycle methods. Mostly found in older code; the one thing still only possible with a class is an **error boundary**.

### 12. What are props?
**Inputs passed to a component from its parent**, like function arguments: `<Greeting name="GK" />`. Props are **read-only**: a component must never change its own props.

### 13. What is state?
Data that a component **owns and can change**, and that affects what it shows. When state changes, React **re-renders** the component with the new value.

### 14. Props vs state?

| | Props | State |
|---|---|---|
| Comes from | The parent | The component itself |
| Can the component change it? | No (read-only) | Yes, with the setter |
| Purpose | Configure a component | Remember changing data |

A parent's state is often passed down as a child's props.

### 15. What is one-way data flow?
Data moves only **down**, from parent to child through props. A child can't change the parent's data directly; it calls a **function the parent passed down**, and the parent updates its own state. This makes it easy to find where any value comes from.

### 16. Why do lists need keys?
A `key` gives each list item a **stable identity**, so when items are added, removed or reordered, React can match old and new items correctly and update only what changed. Keys must be **unique among siblings** and **stable**, usually an ID from the data.

### 17. Why is using the array index as a key a problem?
If the list is **reordered, filtered, or has items inserted** at the front, the indexes move to different items. React then reuses the wrong component for each item, so input text, checkbox state or animations end up on the wrong row. The index is fine only for lists that never change order.

### 18. What is a Fragment?
A wrapper that groups children **without adding an extra element** to the DOM: `<>...</>` or `<React.Fragment>`. Needed because a component must return one parent element.

### 19. Controlled vs uncontrolled components?
- **Controlled:** the input's value lives in **React state**: `value={name}` with `onChange`. React is the single source of truth, so it is easy to validate and change.
- **Uncontrolled:** the **DOM keeps the value**, and you read it when needed with a `ref`. Less code, used for simple forms or file inputs.

### 20. What is conditional rendering?
Showing different UI depending on a condition, using JavaScript inside JSX: a ternary `{isLoggedIn ? <Home /> : <Login />}`, `&&` for "show or nothing", or an early `return`. Careful: `{count && <List />}` shows `0` when count is 0; use `{count > 0 && <List />}`.

### 21. How does React handle events?
With camelCase props like `onClick={handleClick}`, passing a **function**, not a call: `onClick={handleClick}`, not `onClick={handleClick()}`. React gives the handler a **SyntheticEvent**, a wrapper that behaves the same in every browser.

### 22. What is the `children` prop?
Whatever is written **between a component's opening and closing tags**: `<Card><p>Hi</p></Card>` gives `Card` the `<p>` as `props.children`. It lets you build wrapper components like layouts, modals and cards.

### 23. Why must state be treated as immutable?
React decides whether to re-render by checking if the state value is a **new reference**. If you change an array or object in place (`list.push(x)`), the reference is the same, so React may not re-render. Always create a new one: `setList([...list, x])`.

### 24. What is `dangerouslySetInnerHTML`?
React's way to insert raw HTML. The long name is a warning: it skips React's escaping, so using it with user input allows XSS attacks. Clean the HTML first (for example with DOMPurify) if you must use it.
