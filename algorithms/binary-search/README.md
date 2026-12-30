# 🎯 Binary Search

Think of a number from 1 to 100. A good player says 50, and with "higher" or "lower" half of the numbers are gone. Binary search does exactly that on a **sorted** list.

## Step by step

```text
Find 23 in [4, 8, 15, 16, 23, 42]

index    0  1   2   3   4   5
        [4, 8, 15, 16, 23, 42]
         L      M           R      15 < 23, go right
                    L   M   R      23 found at index 4
```

1. Look at the middle of the area between `left` and `right`.
2. Found it? Return the index.
3. Too small? Everything on its left is too small as well, so `left = mid + 1`.
4. Too big? `right = mid - 1`.
5. If `left` passes `right`, the value isn't there.

## Complexity

Time **O(log n)** · Space **O(1)**

| Elements | Linear search, worst case | Binary search, worst case |
|--:|--:|--:|
| 100 | 100 | 7 |
| 1,000,000 | 1,000,000 | 20 |

But the data **must be sorted**. If it isn't and you only search once, a simple loop is faster than sorting first.

## Code

See [`binary_search.py`](binary_search.py) and run it:

```bash
python algorithms/binary-search/binary_search.py
```
```text
left 0 right 5 -> check 15
left 3 right 5 -> check 23
23 is at index 4
left 0 right 5 -> check 15
left 0 right 1 -> check 4
left 1 right 1 -> check 8
5 is at index -1
```

## ⚠️ Common mistakes

- `while left < right` instead of `<=`. You miss the case where only one element is left.
- `left = mid` instead of `mid + 1`. The area may stop shrinking and the loop never ends.
- Using it on a list that isn't sorted. There is no error, just a wrong answer.

**Practice:** [24 · First Big Enough Parcel](../../problems/24-first-big-enough-parcel)

---

[⬅️ Back to algorithms](../README.md)
