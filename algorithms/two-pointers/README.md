# 👉👈 Two Pointers

A "pointer" here is just a **variable that holds an index**. (In languages like C, a pointer is a memory address. Python doesn't give you those directly.) With two of them moving in a smart way, one loop can often replace two nested ones.

## Pattern 1: from both ends

The pointers start at the two ends and walk toward each other. Example: in a **sorted** list, find two numbers with a given sum.

```text
target = 10

[1, 3, 4, 6, 9]
 L           R     1 + 9 = 10, found

target = 7

[1, 3, 4, 6, 9]
 L           R     1 + 9 = 10, too big    → move R left
 L        R        1 + 6 = 7, found
```

**Why is it safe to skip?** If the sum is too big, then the right value is too big even with the *smallest* number available. So it can't be in any pair, and we can drop it.

## Pattern 2: slow and fast

Both start on the left. `fast` reads every element and `slow` shows where to write the next one we keep. Example: remove duplicates from a sorted list, in place.

```text
[1, 1, 2, 2, 3]
 fast reads 1, 1, 2, 2, 3
 slow writes 1, 2, 3          → the first 3 positions are the answer
```

## Complexity

Time **O(n)**, because each pointer only moves in one direction. Space **O(1)**.

## Code

See [`two_pointers.py`](two_pointers.py) and run it:

```bash
python algorithms/two-pointers/two_pointers.py
```
```text
indices with sum 7:  [0, 3]
indices with sum 99: []
without duplicates:  [1, 2, 3]
```

## ⚠️ Common mistakes

- Using pattern 1 for sums on a list that isn't sorted.
- `while left <= right` when you need two *different* elements. Use `<`.
- Forgetting to move a pointer in one of the cases, which gives an endless loop.

**Practice:** [05 · Reverse Array](../../problems/05-reverse-array) · [06 · Valid Palindrome](../../problems/06-valid-palindrome) · [25 · Merge Timetables](../../problems/25-merge-timetables)

---

[⬅️ Back to algorithms](../README.md)
