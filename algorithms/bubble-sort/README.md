# 🫧 Bubble Sort

Compare two neighbours and swap them if they are in the wrong order. Do it from start to end, again and again. In every pass the biggest remaining value "bubbles up" to its final position on the right.

## Step by step

```text
[5, 1, 4, 2]

Pass 1   5>1 swap  [1, 5, 4, 2]
         5>4 swap  [1, 4, 5, 2]
         5>2 swap  [1, 4, 2, 5]     5 is in place
Pass 2   1<4 ok    [1, 4, 2, 5]
         4>2 swap  [1, 2, 4, 5]     4 is in place
Pass 3   1<2 ok    no swaps, so it is sorted
```

## Two details that matter

- After pass `i`, the last `i` elements are final, so the inner loop can stop earlier: `range(n-1-i)`.
- If a whole pass makes **no swap**, the list is sorted and we can stop.

## Complexity

| Case | Time | When |
|---|:-:|---|
| Best | O(n) | Already sorted, thanks to the early stop |
| Average | O(n²) | |
| Worst | O(n²) | Sorted in reverse |

Space is **O(1)**, because it sorts in place. It is also **stable**: equal elements keep their original order, because we swap only when the left one is strictly bigger.

## Code

See [`bubble_sort.py`](bubble_sort.py) and run it:

```bash
python algorithms/bubble-sort/bubble_sort.py
```
```text
after pass 1 [1, 4, 2, 5]
after pass 2 [1, 2, 4, 5]
after pass 3 [1, 2, 4, 5]
sorted: [1, 2, 4, 5]
```

## When to use it

To learn. For real work use Python's `sorted()`, or compare with [merge sort](../merge-sort) to see what a better idea can do.

---

[⬅️ Back to algorithms](../README.md)
