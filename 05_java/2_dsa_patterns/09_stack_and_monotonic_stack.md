# 09 – Stack and Monotonic Stack

**Stack = last in, first out**, like a pile of plates. Use it when the **most recent** item matters first.

## Problem 1: valid brackets
Push each opening bracket. A closing bracket must match the one on top.

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;

public class ValidBrackets {
    static boolean valid(String s) {
        ArrayDeque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(') stack.push(')');           // push the bracket we expect later
            else if (c == '[') stack.push(']');
            else if (c == '{') stack.push('}');
            else if (stack.isEmpty() || stack.pop() != c) return false;
        }
        return stack.isEmpty();                      // anything left was never closed
    }

    public static void main(String[] args) {
        System.out.println(valid("{[()]}") + " " + valid("(]") + " " + valid("(("));
    }
}
```

Output:

```text
true false false
```

## Problem 2: next greater element
For each number, find the first bigger number on its right.

**Brute force:** for each i, scan to the right, O(n²).

**Monotonic stack:** keep numbers that are still waiting for an answer. When a bigger number arrives, it answers everything smaller on top of the stack. Each element is pushed and popped at most once, so it is O(n).

```
a = [4 5 2 10]
4  → stack [4]
5  → 5 > 4, so next(4) = 5       stack [5]
2  → stack [5 2]
10 → next(2) = 10, next(5) = 10  stack [10]
10 has no answer → -1
```

<!-- how-it-works -->
**How it works, step by step**

`a = {4, 5, 2, 10}`:

Blue = still waiting in the stack, green = answer found.

```steps
4 5 2 10 :: i=0 :: Nothing smaller waiting. Waiting: 4 :: b=0
4 5 2 10 :: i=1 :: next(4) = 5. Waiting: 5 :: g=0 b=1
4 5 2 10 :: i=2 :: Nothing smaller waiting. Waiting: 5 2 :: g=0 b=1,2
4 5 2 10 :: i=3 :: next(2) = 10, next(5) = 10. Waiting: 10 :: g=0,1,2 b=3
4 5 2 10 ::  :: End: 10 is still waiting, so its answer is −1. Result `[5, 10, 10, -1]` :: g=0,1,2 r=3
```


```java
import java.util.ArrayDeque;
import java.util.Arrays;

public class NextGreater {
    public static void main(String[] args) {
        int[] a = {4, 5, 2, 10};
        int[] ans = new int[a.length];
        Arrays.fill(ans, -1);
        ArrayDeque<Integer> stack = new ArrayDeque<>();     // indexes waiting for an answer
        for (int i = 0; i < a.length; i++) {
            while (!stack.isEmpty() && a[stack.peek()] < a[i]) {
                ans[stack.pop()] = a[i];
            }
            stack.push(i);
        }
        System.out.println(Arrays.toString(ans));
    }
}
```

Output:

```text
[5, 10, 10, -1]
```

## Problem 3: evaluate an expression such as "2+3*4-6/2"
Multiply and divide straight away. Push the rest, then add everything.

<!-- how-it-works -->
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


```java
import java.util.ArrayDeque;

public class Evaluate {
    static int eval(String s) {
        ArrayDeque<Integer> stack = new ArrayDeque<>();
        int num = 0;
        char op = '+';                         // the operator BEFORE the current number
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) num = num * 10 + (c - '0');
            if (!Character.isDigit(c) || i == s.length() - 1) {
                if (op == '+') stack.push(num);
                else if (op == '-') stack.push(-num);
                else if (op == '*') stack.push(stack.pop() * num);
                else stack.push(stack.pop() / num);
                op = c;
                num = 0;
            }
        }
        int sum = 0;
        for (int x : stack) sum += x;
        return sum;
    }

    public static void main(String[] args) {
        System.out.println(eval("2+3*4-6/2"));
    }
}
```

Output:

```text
11
```

## Problem 4: a stack that gives its minimum in O(1)
Keep a second stack holding the minimum at each level.

<!-- how-it-works -->
**How it works, step by step**

Both stacks move together, so the top of `mins` is always the minimum of what is in `stack`:

| Operation | stack (top on the right) | mins (top on the right) | min = top of mins |
|---|---|---|---|
| push 5 | `[5]` | `[5]` | 5 |
| push 2 | `[5, 2]` | `[5, 2]` | 2 |
| push 7 | `[5, 2, 7]` | `[5, 2, 2]` | 2 |
| pop (7) | `[5, 2]` | `[5, 2]` | 2 |
| pop (2) | `[5]` | `[5]` | 5 |


```java
import java.util.ArrayDeque;

public class MinStackDemo {
    static ArrayDeque<Integer> stack = new ArrayDeque<>();
    static ArrayDeque<Integer> mins = new ArrayDeque<>();

    static void push(int x) {
        stack.push(x);
        mins.push(mins.isEmpty() ? x : Math.min(x, mins.peek()));
    }

    static void pop() {
        stack.pop();
        mins.pop();
    }

    public static void main(String[] args) {
        push(5);
        push(2);
        push(7);
        System.out.println(mins.peek());
        pop();
        pop();
        System.out.println(mins.peek());
    }
}
```

Output:

```text
2
5
```

## Try yourself
1. Build a queue using two stacks.
2. Daily temperatures: how many days until it gets warmer? *(Next greater element, but store the difference of indexes.)*
3. Remove neighbouring duplicates: `"abbaca"` → `"ca"`.

<!-- practice-link -->
**Next:** [Stack and Monotonic Stack: practice questions](09_stack_and_monotonic_stack_practice.md), 17 LeetCode problems by level (Infosys/Accenture, Zoho, Google/Amazon).
