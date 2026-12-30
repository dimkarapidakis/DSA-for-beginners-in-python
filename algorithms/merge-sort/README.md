# 🔀 Merge Sort

Merge sort uses **divide and conquer**: split the list in half, sort each half, then merge the two sorted halves. The trick is that merging two lists that are *already sorted* is easy and fast.

## Step by step

```text
              [5, 2, 8, 1]
split         [5, 2]   [8, 1]
split        [5] [2]   [8] [1]      one element is always sorted
merge         [2, 5]   [1, 8]
merge         [1, 2, 5, 8]
```

**The merge.** One pointer on each half. Take the smaller value and move that pointer. When one half ends, attach the rest of the other.

```text
[2, 5]  [1, 8]    1 is smaller    →  [1]
[2, 5]  [8]       2 is smaller    →  [1, 2]
[5]     [8]       5 is smaller    →  [1, 2, 5]
[]      [8]       attach the rest →  [1, 2, 5, 8]
```

## Recursion

The function calls itself on each half. It needs a **base case** to stop: a list with 0 or 1 elements is already sorted, so return it as it is.

## Complexity

| Case | Time | Space |
|---|:-:|:-:|
| Best, average and worst | O(n log n) | O(n) |

**Why n log n?** You can halve a list of `n` elements about log n times, which gives log n levels. On each level, all the merges together touch `n` elements.

For 1,000,000 elements, that is about 20 million steps. Bubble sort needs up to 500 *billion* comparisons.

## Code

See [`merge_sort.py`](merge_sort.py) and run it:

```bash
python algorithms/merge-sort/merge_sort.py
```
```text
merge [5] + [2] = [2, 5]
merge [8] + [1] = [1, 8]
merge [2, 5] + [1, 8] = [1, 2, 5, 8]
sorted: [1, 2, 5, 8]
```

## ⚠️ Common mistakes

- Forgetting the base case, which ends in a `RecursionError`.
- Forgetting to attach what is left when one half ends.
- Using `<` instead of `<=` in the merge. It still sorts, but equal elements may change order, so the sort is no longer stable.

**Practice:** [25 · Merge Timetables](../../problems/25-merge-timetables)

---

[⬅️ Back to algorithms](../README.md)
