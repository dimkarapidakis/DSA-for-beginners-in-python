# 16 · Shared Stations

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Sets

## 📝 Problem

Two metro lines are given as arrays of station names. Return the stations that appear in **both** lines, in the order they appear in `line_a`. Each station must appear **only once** in the answer.

## 🔍 Examples

**Example 1:**
```text
Input:  line_a = ["Port", "Center", "Park"], line_b = ["Park", "Port", "Airport"]
Output: ["Port", "Park"]
```
**Example 2:**
```text
Input:  line_a = ["A", "B", "A"], line_b = ["A"]
Output: ["A"]
Explanation: A circular line can list a station twice, but the answer has it once.
```

## 📏 Constraints

- `0 <= len(line_a), len(line_b) <= 10^4`

## ✍️ Your turn

```python
def solve(line_a: list[str], line_b: list[str]) -> list[str]:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/16-shared-stations/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Searching `line_b` again for every station of `line_a` is slow. Which structure answers "is it in there?" immediately?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(line_a, line_b):
    stations = set(line_b)
    result = []
    for i in line_a:
        if i in stations:
            result.append(i)
            stations.remove(i)
    return result
```

**How it works.** Turning `line_b` into a set makes every lookup O(1) on average. After a station is added to the answer, we remove it from the set, so if it shows up again in `line_a` it is ignored.

**Complexity:** Time **O(n + m)** · Space **O(m)** for the set, plus the answer

</details>

---

[⬅️ Back to all problems](../../README.md)
