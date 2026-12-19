# Java for Interviews – Study Guide

Read the parts in order: **Core Java → DSA patterns → OOP**.

```mermaid
flowchart LR
    A[Part 1<br/>Core Java<br/>brute force] --> B[Part 2<br/>DSA patterns<br/>faster solutions] --> C[Part 3<br/>OOP<br/>design and theory]
```

## How to use each file
1. Read the idea and the diagram.
2. **Type** the program yourself. Don't copy and paste it.
3. Guess the output before you look at it.
4. Solve "Try yourself" at the end.

## How to run a program
Save it in a file with the same name as its `public class`, for example `Pyramid.java`. Then:

```bash
javac Pyramid.java
java Pyramid
```

Use a separate folder for each OOP program, because several of them reuse class names such as `Student`.

## Part 1: Core Java (`1_core_java/`)

| # | File | What you learn |
|---|---|---|
| 01 | [Introduction](1_core_java/01_introduction.md) | JDK, JRE, JVM, first program, printing |
| 02 | [Variables and data types](1_core_java/02_variables_and_data_types.md) | 8 primitives, casting, overflow, swap |
| 03 | [Operators and input](1_core_java/03_operators_and_input.md) | `%` and `/`, `i++`, Scanner |
| 04 | [Conditions](1_core_java/04_conditions.md) | if-else, switch, leap year |
| 05 | [Loops](1_core_java/05_loops.md) | for, while, nested loops, factorial, Fibonacci |
| 06 | [Character manipulation](1_core_java/06_char_manipulation.md) | `'A' + 3` → `'D'`, wrapping from z to a, Caesar cipher |
| 07 | [Bitwise](1_core_java/07_bitwise.md) | AND, OR, XOR, shifts, bit tricks |
| 08 | [Number problems](1_core_java/08_number_problems.md) | Reverse, palindrome, Armstrong, prime, GCD |
| 09 | [Star patterns](1_core_java/09_star_patterns.md) | A 3-step method, then 14 patterns solved |
| 10 | [Methods](1_core_java/10_methods.md) | Pass by value, overloading |
| 11 | [Arrays](1_core_java/11_arrays.md) | Basics, reverse, second largest |
| 12 | [Array problems](1_core_java/12_array_problems.md) | Brute-force toolkit, 9 solved problems |
| 13 | [2D arrays](1_core_java/13_2d_arrays.md) | Rotate, spiral, multiply |
| 14 | [Strings](1_core_java/14_strings.md) | String pool, methods, StringBuilder |
| 15 | [String problems](1_core_java/15_string_problems.md) | Anagram, compress, expand, palindrome: 9 solved |
| 16 | [Recursion](1_core_java/16_recursion.md) | Base case, power, Tower of Hanoi |
| 17 | [Searching and sorting](1_core_java/17_searching_and_sorting.md) | Big-O, binary search, 5 sorts |
| 18 | [Collections](1_core_java/18_collections.md) | ArrayList, HashMap, Stack, Queue (needed for Part 2) |

**Why star patterns are file 09:** they need only nested loops and characters, not arrays. They also build the row and column thinking you need for arrays and 2D arrays.

## Part 2: DSA patterns (`2_dsa_patterns/`)

| # | File | Example problem |
|---|---|---|
| 01 | [How to pick a pattern](2_dsa_patterns/01_how_to_pick_a_pattern.md) | The clue → pattern table. Read this first |
| 02 | [Two pointers](2_dsa_patterns/02_two_pointers.md) | Pair sum, 3Sum |
| 03 | [Sliding window](2_dsa_patterns/03_sliding_window.md) | Longest substring without repeats |
| 04 | [Prefix sum](2_dsa_patterns/04_prefix_sum.md) | Subarray sum = k |
| 05 | [Hashing](2_dsa_patterns/05_hashing.md) | Two sum, group anagrams |
| 06 | [Binary search](2_dsa_patterns/06_binary_search.md) | Rotated array, search on the answer |
| 07 | [Kadane, greedy, intervals](2_dsa_patterns/07_kadane_greedy_intervals.md) | Maximum subarray, merge intervals |
| 08 | [Linked list, fast and slow](2_dsa_patterns/08_linked_list_fast_slow.md) | Reverse, find a cycle |
| 09 | [Stack](2_dsa_patterns/09_stack_and_monotonic_stack.md) | Valid brackets, next greater element |
| 10 | [Heap](2_dsa_patterns/10_heap_top_k.md) | Kth largest |
| 11 | [Backtracking](2_dsa_patterns/11_backtracking.md) | Subsets, permutations, N-Queens |
| 12 | [Trees](2_dsa_patterns/12_trees.md) | Traversals, BST, common ancestor |
| 13 | [Graphs](2_dsa_patterns/13_graphs.md) | Islands, maze, course schedule |
| 14 | [Dynamic programming](2_dsa_patterns/14_dynamic_programming.md) | Coin change, knapsack, LCS |
| 15 | [Practice list](2_dsa_patterns/15_practice_list.md) | What to solve on LeetCode |

After every topic (02–14) there is a **practice questions** page: LeetCode problems in three levels (Infosys/Accenture, Zoho, Google/Amazon), each with a link, its difficulty and a hint.

## Part 3: OOP (`3_oops/`)

| # | File | What you learn |
|---|---|---|
| 01 | [Class, object, constructor](3_oops/01_class_object_constructor.md) | `this`, `static`, stack and heap |
| 02 | [Encapsulation](3_oops/02_encapsulation.md) | Access modifiers, `final`, immutable class |
| 03 | [Inheritance](3_oops/03_inheritance.md) | `super`, the diamond problem, is-a vs has-a |
| 04 | [Polymorphism](3_oops/04_polymorphism.md) | Overriding, tricky output questions |
| 05 | [Abstraction and interfaces](3_oops/05_abstraction_and_interfaces.md) | Abstract class vs interface |
| 06 | [toString, equals, hashCode](3_oops/06_object_methods.md) | The contract, deep copy, sorting objects |
| 07 | [Exceptions](3_oops/07_exception_handling.md) | try-catch-finally, custom exceptions |
| 08 | [Threads, Java 8, generics](3_oops/08_threads_and_java8.md) | synchronized, lambda, streams |
| 09 | [SOLID and mini project](3_oops/09_solid_and_mini_project.md) | Singleton, a library system |
| 10 | [Interview questions](3_oops/10_interview_questions.md) | 33 questions with short answers |

## Suggested plan (about 5 weeks, 2–3 hours a day)

| Days | Study | You are ready to move on when |
|---|---|---|
| 1–4 | Core 01–08 | You can write prime, palindrome and Caesar cipher without looking |
| 5–6 | Core 09 | You can find the formula for a new pattern using the table |
| 7–13 | Core 10–18 | You can solve array and string questions by brute force |
| 14–28 | DSA 01–14, one pattern a day | You can name the pattern from the clue |
| 29–33 | OOP 01–10 | You can explain each pillar with an example |
| 34–35 | Revision | You have solved again the ones you got wrong |

## Part 4: Java interview questions (`4_java_interview/`)
How Java works inside and what interviewers ask: JVM and memory, String pool, collections internals, exceptions, multithreading and concurrency, garbage collection, Java 8+, output questions, scenario questions and 100 rapid-fire answers. Start at the [overview](4_java_interview/README.md).

## Part 5: Java methods reference (`5_java_methods_reference/`)
Every method of Arrays, String, StringBuilder, StringBuffer, Character, Integer, Math and every collection (ArrayList, LinkedList, HashSet, TreeSet, HashMap, TreeMap, PriorityQueue, ArrayDeque, ...), one page per class, each with a syntax example and its real output. Start at the [overview](5_java_methods_reference/README.md).

**Prefer Python?** The [Python guide](../11_python/README.md) has core Python with every built-in method, the same DSA problems in Python, and Python interview questions.

**Next:** [Low-level design: design patterns](../06_lld_design_patterns/README.md), ten patterns with diagrams and runnable code.
