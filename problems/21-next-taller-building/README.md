# 21 · Next Taller Building

**Difficulty:** 🟠 Medium &nbsp;·&nbsp; **Topic:** Monotonic stack

## 📝 Problem

Buildings stand in a row and `heights[i]` is the height of building `i`. For each building, find the height of the **first building to its right that is strictly taller**. If there is none, use `-1`. Return the answers as an array.

## 🔍 Examples

**Example 1:**
```text
Input:  heights = [4, 2, 6, 5]
Output: [6, 6, -1, -1]
```
**Example 2:**
```text
Input:  heights = [1, 2, 3]
Output: [2, 3, -1]
```

## 📏 Constraints

- `1 <= len(heights) <= 10^5`
- `1 <= heights[i] <= 1000`

**🚀 Follow-up:** Two loops give O(n²). Can you do it in O(n)?

## ✍️ Your turn

```python
def solve(heights: list[int]) -> list[int]:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/21-next-taller-building/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Keep a stack with the buildings that are still waiting for an answer. When a new building arrives, which of them does it answer?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(heights):
    result = [-1] * len(heights)
    stack = []
    for i in range(len(heights)):
        while len(stack) > 0 and heights[i] > heights[stack[-1]]:
            waiting = stack.pop()
            result[waiting] = heights[i]
        stack.append(i)
    return result
```

**How it works.** The stack holds the indices of buildings that have not found a taller one yet. Every new building pops all the shorter ones from the top, since it is their answer, and then waits in the stack itself. Whoever is left at the end keeps the `-1`.

There is a `while` inside the `for`, but each index is pushed once and popped at most once, so the total work is O(n).

**Complexity:** Time **O(n)** · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
