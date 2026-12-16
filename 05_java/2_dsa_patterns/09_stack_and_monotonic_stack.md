# 09 – Stack and Monotonic Stack

**Stack = last in, first out**, like a pile of plates. Use it when the **most recent** item matters first.

## Problem 1: valid brackets
Push each opening bracket. A closing bracket must match the one on top.

<!-- how-it-works -->
**How it works, step by step**

`"{[()]}"`. Opening brackets push the closer we expect; a closing bracket must match the top:

| char | Action | Stack (top on the right) |
|---|---|---|
| { | opening: push the expected '}' | `}` |
| [ | opening: push the expected ']' | `} ]` |
| ( | opening: push the expected ')' | `} ] )` |
| ) | closing: pop ')', matches | `} ]` |
| ] | closing: pop ']', matches | `}` |
| } | closing: pop '}', matches | (empty) |
| (end) | stack empty → valid |  |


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

```mermaid
flowchart LR
    e4((4)) -- "next greater" --> e5((5))
    e5 -- "next greater" --> e10((10))
    e2((2)) -- "next greater" --> e10
    e10 -.-> none(["none: −1"])
```

The stack holds numbers still waiting for an answer, and the values in it always decrease from bottom to top:

| i | a[i] | Pops (answers found) | Stack values (top on the right) |
|---|---|---|---|
| 0 | 4 | – | `4` |
| 1 | 5 | next(4) = 5 | `5` |
| 2 | 2 | – | `5 2` |
| 3 | 10 | next(2) = 10, next(5) = 10 | `10` |
| (end) |  | still waiting → −1: 10 |  |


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
