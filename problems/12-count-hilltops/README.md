# 12 · Count Hilltops

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Neighbours in an array

## 📝 Problem

A hiking trail is described by an array `heights`. A **hilltop** is a point that is strictly higher than both the point before it and the point after it. Return the number of hilltops.

The first and the last point can never be hilltops, because they have only one neighbour.

## 🔍 Examples

**Example 1:**
```text
Input:  heights = [1, 5, 2, 6, 3]
Output: 2
Explanation: The hilltops are 5 and 6.
```
**Example 2:**
```text
Input:  heights = [1, 4, 4, 2]
Output: 0
Explanation: Neither 4 is strictly higher than both neighbours.
```

## 📏 Constraints

- `0 <= len(heights) <= 10^5`
- `0 <= heights[i] <= 9000`

## ✍️ Your turn

```python
def solve(heights: list[int]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/12-count-hilltops/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Loop over indices, not values, so you can look at `i-1` and `i+1`. Which indices do you have to leave out?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(heights):
    count = 0
    for i in range(1, len(heights)-1):
        if heights[i] > heights[i-1] and heights[i] > heights[i+1]:
            count += 1
    return count
```

**How it works.** The loop runs from the second to the second-to-last index, so `i-1` and `i+1` always exist. With fewer than 3 points the range is empty and the answer stays 0.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
