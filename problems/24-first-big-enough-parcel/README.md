# 24 · First Big Enough Parcel

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Binary search

## 📝 Problem

The areas of some land parcels are given in the array `areas`, **sorted from smallest to largest**. Return the index of the **first** parcel with an area of at least `needed`. If no parcel is big enough, return `-1`.

## 🔍 Examples

**Example 1:**
```text
Input:  areas = [100, 250, 250, 400], needed = 200
Output: 1
```
**Example 2:**
```text
Input:  areas = [100, 250], needed = 300
Output: -1
```

## 📏 Constraints

- `0 <= len(areas) <= 10^5`
- `1 <= areas[i], needed <= 10^9`

**🚀 Follow-up:** A simple loop is O(n). Can you do it in O(log n)?

## ✍️ Your turn

```python
def solve(areas: list[int], needed: int) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/24-first-big-enough-parcel/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Look at the middle parcel. If it is big enough, it might be the answer, but there could be an earlier one. Which half can you throw away?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(areas, needed):
    left = 0
    right = len(areas)-1
    answer = -1
    while left <= right:
        mid = (left + right) // 2
        if areas[mid] >= needed:
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
    return answer
```

**How it works.** This is binary search that doesn't stop at the first match. When the middle parcel is big enough we remember it and keep looking on the left for an earlier one. When it is too small, everything on its left is too small as well, so we go right. Each step halves the search area.

**Complexity:** Time **O(log n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
