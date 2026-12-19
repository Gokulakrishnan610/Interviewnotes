# 01 – Introduction to Python

## What is Python?
A high-level, **interpreted**, **dynamically typed** language that is famous for being easy to read. In a coding round where you may pick any language, Python lets you write the same solution in **about half the lines** of Java: no class, no `main`, no types, no `Scanner`.

| | Java | Python |
|---|---|---|
| Run | Compile with `javac`, run with `java` | Just run `python3 file.py` |
| Types | Declared: `int x = 5;` | Decided at run time: `x = 5` |
| Blocks | `{ }` | **Indentation** (4 spaces) |
| Statement end | `;` | New line |
| Integer size | `int` overflows past 2³¹ − 1 | `int` has **no limit** |
| Read a line | `new Scanner(System.in).nextLine()` | `input()` |
| Print | `System.out.println(x)` | `print(x)` |

## How Python runs your code

```mermaid
flowchart LR
    A[hello.py<br/>source code] --> B[Compiler<br/>inside python3]
    B --> C[Bytecode<br/>.pyc]
    C --> D[Python Virtual Machine<br/>runs it line by line]
```

Python first compiles your file to **bytecode**, then the **Python Virtual Machine (PVM)** runs that bytecode. You never see this step: you just run `python3 hello.py`.

## Your first program

```python
print("Hello, Zoho!")
print("Sum:", 2 + 3)
```

Output:

```text
Hello, Zoho!
Sum: 5
```

Run it:

```bash
python3 hello.py
```

## Indentation is the syntax
Python uses **indentation** instead of `{ }`. Everything indented under a line ending in `:` belongs to it. Use **4 spaces**, never mix tabs and spaces.

```python
marks = 72
if marks >= 50:
    print("pass")          # inside the if
    print("well done")     # still inside
print("end")               # outside: always runs
```

Output:

```text
pass
well done
end
```

A wrong indent is an error (`IndentationError`), not a style issue.

## Comments

```python
# A single-line comment

"""
A multi-line string. When it is the first line of a function,
it becomes the function's documentation (a docstring).
"""
x = 5  # a comment after code
```

## print() in detail

`print` puts a **space between values** and a **new line at the end**. You can change both.

```python
name = "GK"
age = 22
print(name, age)                 # space between values
print(name, age, sep=", ")       # custom separator
print("no newline", end=" | ")   # custom ending
print("same line")
print(f"{name} is {age} years old")        # f-string: the best way
print(f"{3.14159:.2f}", f"{7:03d}")        # 2 decimals, zero padding
a = [1, 2, 3]
print(a)                         # the list, with brackets
print(*a)                        # items separated by spaces
print(*a, sep="")                # items joined
print()                          # an empty line
print("done")
```

Output:

```text
GK 22
GK, 22
no newline | same line
GK is 22 years old
3.14 007
[1, 2, 3]
1 2 3
123

done
```

**`print(*a)`** is used all the time in coding rounds: the expected output is usually `1 2 3`, not `[1, 2, 3]`.

## Python versions
Use **Python 3** (3.8 or newer). Python 2 is dead: `print "x"` without brackets is Python 2 syntax and an error in Python 3. Online judges usually say the version; everything in these notes works on 3.9+, and the few 3.10+ features are marked.

## Try yourself
1. Print your name and college on one line, separated by ` - `.
2. Print the numbers 1 2 3 4 5 on one line using `print(*range(1, 6))`.
3. Print `3.14159` with 3 decimal places.
