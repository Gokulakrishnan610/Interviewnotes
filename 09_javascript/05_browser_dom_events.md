# 05 – Browser, DOM and Events

### 1. What is the DOM?
The Document Object Model: the browser's **tree of objects** made from the HTML. Each tag becomes a node. JavaScript reads and changes the page through it, for example `document.querySelector("#title").textContent = "Hi"`.

### 2. What is the BOM?
The Browser Object Model: objects for the browser itself rather than the page, such as `window`, `location` (URL), `history`, `navigator` (browser info) and `screen`.

### 3. How does the browser show a page?
1. Parse the HTML into the **DOM** tree.
2. Parse the CSS into the **CSSOM** tree.
3. Combine them into the **render tree** (only visible elements).
4. **Layout:** work out the size and position of every element.
5. **Paint:** draw the pixels.

### 4. Reflow vs repaint?
- **Reflow (layout):** the position or size of elements has to be recalculated, for example after changing width or adding elements. Expensive.
- **Repaint:** only the look changes (colour, visibility), with no layout change. Cheaper.

Changing many styles one by one can cause many reflows, so batch DOM changes.

### 5. What is event bubbling?
When an element is clicked, the event runs on that element first, then on its **parent**, then its grandparent, up to `document`. It "bubbles up".

### 6. What is event capturing?
The opposite direction: the event travels **down** from `document` to the target first. Listeners run in this phase only if added with `addEventListener(type, fn, true)`. The full order is capture (down) → target → bubble (up).

### 7. What is event delegation?
Putting **one listener on a parent** instead of one on every child. Because events bubble, the parent receives clicks from all children and checks `event.target` to see which one was clicked. It uses less memory and also works for children added later.

### 8. preventDefault vs stopPropagation?
- `preventDefault()` stops the browser's **default action**: a form submitting, a link opening.
- `stopPropagation()` stops the event from **bubbling** to parent elements.

They are unrelated; you may need one, the other or both.

### 9. event.target vs event.currentTarget?
`target` is the element that was **actually clicked**. `currentTarget` is the element **whose listener is running** right now. With delegation, they differ.

### 10. localStorage vs sessionStorage vs cookies?

| | localStorage | sessionStorage | Cookies |
|---|---|---|---|
| Size | About 5–10 MB | About 5 MB | About 4 KB each |
| Lifetime | Until cleared | Until the tab closes | Until the expiry date you set |
| Sent to the server with requests | No | No | **Yes, automatically** |
| Readable by JavaScript | Yes | Yes | Yes, unless `HttpOnly` |

### 11. Where should an auth token be stored?
In an **`HttpOnly`, `Secure`, `SameSite` cookie**: JavaScript can't read it, so an XSS attack can't steal it. localStorage is simpler but any script running on the page can read it. Many apps keep a short-lived access token in memory and the refresh token in an HttpOnly cookie.

### 12. What do `async` and `defer` do on a script tag?
A normal `<script>` **stops HTML parsing** until it downloads and runs.
- `async`: downloads in the background, runs **as soon as it is ready** (order not guaranteed). Good for independent scripts like analytics.
- `defer`: downloads in the background, runs **after the HTML is parsed**, in order. Good for your app's own scripts.

### 13. DOMContentLoaded vs load?
`DOMContentLoaded` fires when the HTML is parsed and the DOM is ready. `load` fires later, when **everything**, including images and stylesheets, has loaded.

### 14. What is CORS?
A browser safety rule: a page can only read responses from **another origin** (domain, protocol or port) if that server allows it with `Access-Control-Allow-Origin` headers. It is enforced by the browser, so the fix is on the **server**. Full details in [Web and APIs](../07_cs_fundamentals/05_web_and_apis.md).

### 15. What is XSS and how do you prevent it?
Cross-site scripting: an attacker gets their script to run on your page, usually through user input shown as HTML. Prevent it by **escaping output** (use `textContent`, not `innerHTML`, for user data), using a Content Security Policy, and HttpOnly cookies. React escapes text in JSX by default.

### 16. What is CSRF?
Cross-site request forgery: another site makes the user's browser send a request to your site, and the browser attaches the user's cookies. Prevent it with `SameSite` cookies and CSRF tokens.

### 17. fetch vs axios?
`fetch` is built into the browser. Axios is a library that adds automatic JSON parsing, request and response interceptors, timeouts, and treating 4xx/5xx as errors. **Note:** `fetch` does **not** reject on 404 or 500; you must check `response.ok`.

### 18. What is the difference between `innerHTML`, `innerText` and `textContent`?
- `innerHTML` reads or writes **HTML** (tags are parsed, so it is an XSS risk with user data).
- `textContent` reads or writes **raw text**, fast, includes hidden text.
- `innerText` reads text **as shown on screen** (respects CSS, slower).

### 19. What is a Service Worker?
A script that runs in the background, between the page and the network. It can cache files so the site **works offline**, and it enables push notifications. These notes use one to work offline.
