# 15 – List Problems (Brute Force)

The goal here is to **get a correct answer with simple loops**. The [DSA patterns](../2_dsa_patterns/01_how_to_pick_a_pattern.md) part shows faster ways for many of these. Every program reads its input like a coding round.

## The brute-force toolkit

| Task | Loops | Time |
|---|---|---|
| Check every element | `for i in range(n)` | O(n) |
| Check every **pair** | `i`, then `j` from `i + 1` | O(n²) |
| Check every **subarray** | start `i`, end `j` from `i`, keep a running sum | O(n²) |
| Check every **triplet** | `i`, `j`, `k` | O(n³) |

A **subarray** is a continuous part: `[2, 3]` is a subarray of `[1, 2, 3]`; `[1, 3]` is not.

## 1. Largest, smallest and second largest

```python
a = list(map(int, input().split()))
first = second = float("-inf")
for x in a:
    if x > first:
        second = first           # the old largest becomes second
        first = x
    elif first > x > second:     # skip duplicates of the largest
        second = x
print(max(a), min(a), first, second)
print(sorted(set(a))[-2])        # the short way
```

Input:

```input
12 35 1 10 35 34
```

Output:

```text
35 1 35 34
34
```

## 2. Reverse in place with two indexes

```python
a = list(map(int, input().split()))
i, j = 0, len(a) - 1
while i < j:
    a[i], a[j] = a[j], a[i]
    i += 1
    j -= 1
print(*a)
```

Input:

```input
1 2 3 4 5
```

Output:

```text
5 4 3 2 1
```

## 3. Two sum: every pair

```python
a = list(map(int, input().split()))
target = int(input())
for i in range(len(a)):
    for j in range(i + 1, len(a)):          # i + 1: never pair an item with itself
        if a[i] + a[j] == target:
            print(i, j)
```

Input:

```input
2 7 11 15 3 6
9
```

Output:

```text
0 1
4 5
```

## 4. All subarrays and the maximum sum

```python
a = list(map(int, input().split()))
best = a[0]
for i in range(len(a)):
    s = 0
    for j in range(i, len(a)):
        s += a[j]                     # extend the subarray by one item
        print(s, end=" ")
        best = max(best, s)
    print()
print("max =", best)
```

Input:

```input
-2 3 4 -1
```

Output:

```text
-2 1 5 4
3 7 6
4 3
-1
max = 7
```

## 5. Frequency of each element (in order of first appearance)

```python
a = list(map(int, input().split()))
freq = {}
for x in a:
    freq[x] = freq.get(x, 0) + 1
for x, c in freq.items():
    print(x, c)
```

Input:

```input
1 2 2 3 1 2
```

Output:

```text
1 2
2 3
3 1
```

## 6. Remove duplicates, keep the order

```python
a = list(map(int, input().split()))
result = []
for x in a:
    if x not in result:
        result.append(x)
print(*result)
print(*dict.fromkeys(a))     # the short way
```

Input:

```input
4 5 4 1 5 2
```

Output:

```text
4 5 1 2
4 5 1 2
```

## 7. Move all zeros to the end

```python
a = list(map(int, input().split()))
pos = 0
for x in a:
    if x != 0:
        a[pos] = x
        pos += 1
for i in range(pos, len(a)):
    a[i] = 0
print(*a)
```

Input:

```input
0 1 0 3 12
```

Output:

```text
1 3 12 0 0
```

## 8. Rotate by k

```python
a = list(map(int, input().split()))
k = int(input())
n = len(a)
k %= n                              # rotating by n gives the same list
print("left: ", *(a[k:] + a[:k]))
print("right:", *(a[-k:] + a[:-k]))
```

Input:

```input
1 2 3 4 5 6
2
```

Output:

```text
left:  3 4 5 6 1 2
right: 5 6 1 2 3 4
```

## 9. Missing number from 1..n

```python
a = list(map(int, input().split()))
n = len(a) + 1
print(n * (n + 1) // 2 - sum(a))
```

Input:

```input
1 2 4 6 3 7 8
```

Output:

```text
5
```

## 10. Leaders: elements bigger than everything on their right

```python
a = list(map(int, input().split()))
leaders = []
biggest = float("-inf")
for i in range(len(a) - 1, -1, -1):     # walk from the right
    if a[i] > biggest:
        leaders.append(a[i])
        biggest = a[i]
print(*leaders[::-1])
```

Input:

```input
16 17 4 3 5 2
```

Output:

```text
17 5 2
```

## 11. Merge two sorted lists

```python
a = list(map(int, input().split()))
b = list(map(int, input().split()))
i = j = 0
merged = []
while i < len(a) and j < len(b):
    if a[i] <= b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1
merged += a[i:] + b[j:]             # whatever is left
print(*merged)
```

Input:

```input
1 4 7 10
2 3 8
```

Output:

```text
1 2 3 4 7 8 10
```

## 12. Equilibrium index and pivot

```python
a = list(map(int, input().split()))
total = sum(a)
left = 0
for i in range(len(a)):
    if left == total - left - a[i]:
        print("index", i)
        break
    left += a[i]
else:
    print(-1)
```

Input:

```input
-7 1 5 2 -4 3 0
```

Output:

```text
index 3
```

## 13. Sort odd numbers ascending, then even numbers descending (Zoho style)

```python
a = list(map(int, input().split()))
odds = sorted(x for x in a if x % 2 == 1)
evens = sorted((x for x in a if x % 2 == 0), reverse=True)
print(*(odds + evens))
```

Input:

```input
5 8 11 6 2 1 7
```

Output:

```text
1 5 7 11 8 6 2
```

## 14. Wave form: a[0] ≥ a[1] ≤ a[2] ≥ a[3] ...

```python
a = sorted(map(int, input().split()))
for i in range(0, len(a) - 1, 2):
    a[i], a[i + 1] = a[i + 1], a[i]     # swap neighbours in pairs
print(*a)
```

Input:

```input
10 5 6 3 2 20 100 80
```

Output:

```text
3 2 6 5 20 10 100 80
```

## 15. Count pairs with a given difference

```python
a = list(map(int, input().split()))
k = int(input())
count = 0
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if abs(a[i] - a[j]) == k:
            count += 1
print(count)
```

Input:

```input
1 5 3 4 2
3
```

Output:

```text
2
```

## Try yourself
1. Find the element that appears more than n/2 times.
2. Print all triplets that add up to zero (brute force, three loops).
3. Find the longest run of consecutive equal numbers.
4. Rearrange so positives and negatives alternate, keeping their order.
