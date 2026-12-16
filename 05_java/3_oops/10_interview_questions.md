# 10 – Java Interview Questions

## The four pillars in one line each

| Pillar | Meaning | Keyword to mention |
|---|---|---|
| Encapsulation | Protect the data | `private`, getters and setters |
| Inheritance | Reuse a parent's code | `extends`, `super` |
| Polymorphism | One call, many behaviours | Overloading, overriding |
| Abstraction | Show what, hide how | `abstract`, `interface` |

## Core Java
1. **JDK, JRE, JVM?** Develop, run, execute the bytecode.
2. **Is Java pass by value or by reference?** Always by value. For objects, the copied value is the address.
3. **`==` vs `equals()`?** `==` compares addresses for objects. `equals()` compares content if it is overridden.
4. **Why is String immutable?** For the String pool, thread safety, security, and reliable HashMap keys.
5. **String vs StringBuilder vs StringBuffer?** Immutable; changeable and fast; changeable and synchronized.
6. **What is autoboxing?** Automatic conversion from a primitive to its wrapper, `int` → `Integer`.
7. **What does `Integer a = 127, b = 127; a == b` give? And for 128?** `true`, then normally `false`. Java caches Integers from -128 to 127. Use `equals()`.
8. **Array vs ArrayList?** Fixed size and allows primitives; grows automatically and holds only objects.
9. **What is garbage collection?** The JVM removes objects that can no longer be reached.
10. **Stack vs heap?** Method calls and local variables; objects.

## OOP
11. **Overloading vs overriding?** Different parameters, decided at compile time; same parameters in a child, decided at run time.
12. **Abstract class vs interface?** Shared code and one parent; a contract, and many allowed.
13. **Why no multiple inheritance with classes?** The diamond problem.
14. **Can you override a static method?** No, it is only hidden.
15. **Can a constructor be private?** Yes. Singleton uses it.
16. **Can a constructor be final or static?** No.
17. **Composition vs inheritance?** has-a vs is-a. Prefer composition.
18. **What is `super()`?** A call to the parent's constructor. It must come first.
19. **What is dynamic method dispatch?** The JVM picks the overridden method from the object's real type at run time.
20. **What is an immutable class?** An object that can't change: final class, private final fields, no setters, copies of changeable objects.

## Collections
21. **How does HashMap work?** hashCode → bucket → equals. Long buckets become trees.
22. **HashMap vs TreeMap vs LinkedHashMap?** No order; sorted by key; insertion order.
23. **List vs Set vs Map?** Ordered with duplicates; no duplicates; key and value.
24. **Comparable vs Comparator?** One natural order inside the class; many orders outside it.
25. **Fail-fast vs weakly consistent iterators?** The first throws `ConcurrentModificationException` if the collection changes. The second, as in `ConcurrentHashMap`, doesn't.

## Exceptions, threads and Java 8
26. **Checked vs unchecked?** Checked by the compiler, or not.
27. **throw vs throws?** Create an exception now; declare that one may come.
28. **final, finally, finalize?** Cannot change; always-run block; old cleanup method.
29. **Runnable vs Thread?** Implementing Runnable leaves you free to extend another class.
30. **What is a deadlock?** Two threads each wait forever for the other's lock. Avoid it by always taking locks in the same order.
31. **What is `volatile`?** It makes threads see the latest value of a variable. It does **not** make `count++` safe.
32. **What is a functional interface?** An interface with one abstract method. Lambdas use it.
33. **`map` vs `filter`?** Change each element; keep only some elements.

## Guess the output

```java
public class GuessOutput {
    static int test() {
        int x = 1;
        try {
            return x;
        } finally {
            x = 2;              // too late: the value 1 was already saved for the return
        }
    }

    public static void main(String[] args) {
        String a = "ja" + "va";
        String b = "java";
        String c = "ja";
        String d = c + "va";
        System.out.println(a == b);          // joined at compile time: same pool object
        System.out.println(b == d);          // joined at run time: a new object
        System.out.println(test());
        System.out.println(1 + 2 + "3" + 4 + 5);
        System.out.println('a' + 1);
        Integer p = 127, q = 127;
        System.out.println(p == q);
    }
}
```

Output:

```text
true
false
1
3345
98
true
```

## How to answer an OOP question
1. **Definition** in one line.
2. **Real-life example**, such as the ATM for encapsulation.
3. **Where you used it**: the MVC project (encapsulation in `Student`) or the parking lot (inheritance in `Vehicle`).
