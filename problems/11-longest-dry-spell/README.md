# 11 · Longest Dry Spell

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Counting

## 📝 Problem

You are given an array `rain`, where `rain[i]` is the rainfall of day `i` in millimetres. Return the length of the **longest run of consecutive days without rain** (days where the value is `0`).

## 🔍 Examples

**Example 1:**
```text
Input:  rain = [0, 0, 5, 0, 0, 0, 2]
Output: 3
Explanation: Days 3, 4 and 5 are dry.
```
**Example 2:**
```text
Input:  rain = [4, 1, 7]
Output: 0
```

## 📏 Constraints

- `0 <= len(rain) <= 10^5`
- `0 <= rain[i] <= 500`

## ✍️ Your turn

```python
def solve(rain: list[int]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/11-longest-dry-spell/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

You need two numbers: the length of the run you are in right now, and the best run so far. What happens to the first one when it rains?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(rain):
    current = 0
    longest = 0
    for i in rain:
        if i == 0:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest
```

**How it works.** `current` grows on every dry day and falls back to 0 when it rains. `longest` keeps the biggest value `current` ever reached. Updating it inside the loop means a dry spell at the very end is counted too.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
