# 17 · First Solo Visitor

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Hash maps

## 📝 Problem

A museum logs the ticket id of everyone who enters. Return the **first id in the log that appears exactly once**. If there is no such id, return `-1`.

## 🔍 Examples

**Example 1:**
```text
Input:  visitors = [7, 3, 7, 5, 3, 9]
Output: 5
Explanation: 5 and 9 appear once, and 5 comes first.
```
**Example 2:**
```text
Input:  visitors = [2, 2]
Output: -1
```

## 📏 Constraints

- `0 <= len(visitors) <= 10^5`
- `1 <= visitors[i] <= 10^9`

## ✍️ Your turn

```python
def solve(visitors: list[int]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/17-first-solo-visitor/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

While you are reading an id for the first time, you can't know if it will come back later. So count first, decide second.

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(visitors):
    freq = {}
    for i in visitors:
        if i in freq:
            freq[i] += 1
        else:
            freq[i] = 1

    for i in visitors:
        if freq[i] == 1:
            return i
    return -1
```

**How it works.** The first loop counts every id, like problem 07. The second loop goes through the log again in its original order and returns the first id with a count of 1. Two loops one after the other are still O(n), because they are not nested.

**Complexity:** Time **O(n)** · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
