# 09 – Stack and Monotonic Stack

In Python a stack is just a list: `append` to push, `pop` to pop, `st[-1]` to peek, `not st` for empty.

**Use a stack when** the most recent unfinished thing must be handled first: matching brackets, undo, evaluating expressions, going back in DFS.

**Monotonic stack:** a stack kept in increasing or decreasing order. It answers "next greater / next smaller element" for every position in O(n).

## Problem 1: valid brackets

**How it works, step by step**

`"{[()]}"`. An opening bracket pushes the closer we expect; a closing bracket must match the top:

Green = characters already handled.

```steps
{ [ ( ) ] } :: i=0 :: '{' opens: push '}'. Stack (top on the right): `}` :: g=0..0
{ [ ( ) ] } :: i=1 :: '[' opens: push ']'. Stack (top on the right): `} ]` :: g=0..1
{ [ ( ) ] } :: i=2 :: '(' opens: push ')'. Stack (top on the right): `} ] )` :: g=0..2
{ [ ( ) ] } :: i=3 :: ')' closes: pop ')', it matches. Stack (top on the right): `} ]` :: g=0..3
{ [ ( ) ] } :: i=4 :: ']' closes: pop ']', it matches. Stack (top on the right): `}` :: g=0..4
{ [ ( ) ] } :: i=5 :: '}' closes: pop '}', it matches. Stack (top on the right): empty → **valid** :: g=0..5
```

```python
s = input().strip()
expect = {"(": ")", "[": "]", "{": "}"}
st = []
ok = True
for ch in s:
    if ch in expect:
        st.append(expect[ch])        # push the closer we will need
    elif not st or st.pop() != ch:
        ok = False
        break
print(ok and not st)
```

Input:

```input
{[()]}
```

Output:

```text
True
```

## Problem 2: next greater element
Walk left to right. The stack holds indexes **still waiting** for a bigger number. When a bigger number arrives, it is the answer for everything smaller on the stack.

**How it works, step by step**

`a = [4, 5, 2, 10]`:

Blue = still waiting in the stack, green = answer found.

```steps
4 5 2 10 :: i=0 :: Nothing smaller waiting. Waiting: 4 :: b=0
4 5 2 10 :: i=1 :: next(4) = 5. Waiting: 5 :: g=0 b=1
4 5 2 10 :: i=2 :: Nothing smaller waiting. Waiting: 5 2 :: g=0 b=1,2
4 5 2 10 :: i=3 :: next(2) = 10, next(5) = 10. Waiting: 10 :: g=0,1,2 b=3
4 5 2 10 ::  :: End: 10 is still waiting, so its answer is −1. Result `[5, 10, 10, -1]` :: g=0,1,2 r=3
```

```python
a = list(map(int, input().split()))
ans = [-1] * len(a)
st = []                                  # indexes, values decreasing
for i, x in enumerate(a):
    while st and a[st[-1]] < x:
        ans[st.pop()] = x
    st.append(i)
print(ans)
```

Input:

```input
4 5 2 10
```

Output:

```text
[5, 10, 10, -1]
```

## Problem 3: evaluate an expression such as "2+3*4-6/2"
Push each number with its sign. For `*` and `/`, combine with the top straight away. At the end, add everything up.

**How it works, step by step**

`"2+3*4-6/2"`. Each number is handled when the operator after it (or the end) arrives:

| Number | Operator before it | Action | Stack | Next operator |
|---|---|---|---|---|
| 2 | + | op '+': push 2 | `2` | + |
| 3 | + | op '+': push 3 | `2 3` | * |
| 4 | * | op '*': pop 3, push 3 × 4 = 12 | `2 12` | - |
| 6 | - | op '-': push −6 | `2 12 -6` | / |
| 2 | / | op '/': pop -6, push -6 / 2 = -3 | `2 12 -3` | (end) |
|  |  | add everything: 2 + 12 + -3 | = 11 |  |

```python
s = input().strip()
st = []
num = 0
op = "+"
for i, ch in enumerate(s):
    if ch.isdigit():
        num = num * 10 + int(ch)
    if (not ch.isdigit() and ch != " ") or i == len(s) - 1:
        if op == "+":
            st.append(num)
        elif op == "-":
            st.append(-num)
        elif op == "*":
            st.append(st.pop() * num)
        else:
            st.append(int(st.pop() / num))   # divide, rounding towards 0
        op = ch
        num = 0
print(sum(st))
```

Input:

```input
2+3*4-6/2
```

Output:

```text
11
```

## Problem 4: a stack that gives its minimum in O(1)

**How it works, step by step**

Both stacks move together, so the top of `mins` is always the minimum of what is in `stack`:

| Operation | stack (top on the right) | mins (top on the right) | min = top of mins |
|---|---|---|---|
| push 5 | `[5]` | `[5]` | 5 |
| push 2 | `[5, 2]` | `[5, 2]` | 2 |
| push 7 | `[5, 2, 7]` | `[5, 2, 2]` | 2 |
| pop (7) | `[5, 2]` | `[5, 2]` | 2 |
| pop (2) | `[5]` | `[5]` | 5 |

```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.mins = []                   # mins[-1] = minimum of the whole stack

    def push(self, x):
        self.stack.append(x)
        self.mins.append(min(x, self.mins[-1]) if self.mins else x)

    def pop(self):
        self.mins.pop()
        return self.stack.pop()

    def get_min(self):
        return self.mins[-1]

s = MinStack()
for x in [5, 2, 7]:
    s.push(x)
print(s.get_min())
s.pop()
s.pop()
print(s.get_min())
```

Output:

```text
2
5
```

## Problem 5: daily temperatures and stock span

```python
temps = [73, 74, 75, 71, 69, 72, 76, 73]
wait = [0] * len(temps)
st = []
for i, t in enumerate(temps):
    while st and temps[st[-1]] < t:
        j = st.pop()
        wait[j] = i - j                  # days until a warmer day
    st.append(i)
print(wait)

prices = [100, 80, 60, 70, 60, 75, 85]
span = []
st = []                                  # indexes of prices greater than today
for i, p in enumerate(prices):
    while st and prices[st[-1]] <= p:
        st.pop()
    span.append(i - st[-1] if st else i + 1)
    st.append(i)
print(span)
```

Output:

```text
[1, 1, 4, 2, 1, 1, 0, 0]
[1, 1, 1, 2, 1, 4, 6]
```

## Problem 6: largest rectangle in a histogram

```python
h = [2, 1, 5, 6, 2, 3]
st = []
best = 0
for i, x in enumerate(h + [0]):          # the 0 at the end flushes the stack
    while st and h[st[-1]] > x:
        height = h[st.pop()]
        left = st[-1] + 1 if st else 0
        best = max(best, height * (i - left))
    st.append(i)
print(best)
```

Output:

```text
10
```

## Problem 7: decode a string like "3[a2[c]]"

```python
s = "3[a2[c]]"
st = []
cur, num = "", 0
for ch in s:
    if ch.isdigit():
        num = num * 10 + int(ch)
    elif ch == "[":
        st.append((cur, num))            # save what we had
        cur, num = "", 0
    elif ch == "]":
        prev, k = st.pop()
        cur = prev + cur * k
    else:
        cur += ch
print(cur)
```

Output:

```text
accaccacc
```

## Try yourself
1. Next smaller element to the left.
2. Remove k digits to make the smallest number.
3. Simplify a Unix path like `/a/./b/../../c/`.

<!-- practice-link -->
**Next:** [Stack and Monotonic Stack: practice questions](09_stack_and_monotonic_stack_practice.md), 17 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
