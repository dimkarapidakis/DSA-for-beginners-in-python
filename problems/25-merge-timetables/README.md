# 25 · Merge Timetables

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Two pointers

## 📝 Problem

The arrays `bus` and `tram` contain departure times in minutes after midnight. Each one is **sorted** and has no repeated values. Return one sorted array with all the departure times. If a bus and a tram leave at the **same time**, that time must appear **only once**.

You may not use `sort()` or `sorted()`.

## 🔍 Examples

**Example 1:**
```text
Input:  bus = [10, 30, 50], tram = [20, 30, 60]
Output: [10, 20, 30, 50, 60]
```
**Example 2:**
```text
Input:  bus = [], tram = [5]
Output: [5]
```

## 📏 Constraints

- `0 <= len(bus), len(tram) <= 10^4`
- `0 <= bus[i], tram[i] < 1440`

## ✍️ Your turn

```python
def solve(bus: list[int], tram: list[int]) -> list[int]:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/25-merge-timetables/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Put one finger on the start of each array. The smaller value goes in the answer and its finger moves. What do you do when they are equal, and when one array ends?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(bus, tram):
    i = 0
    j = 0
    result = []
    while i < len(bus) and j < len(tram):
        if bus[i] < tram[j]:
            result.append(bus[i])
            i += 1
        elif bus[i] > tram[j]:
            result.append(tram[j])
            j += 1
        else:
            result.append(bus[i])
            i += 1
            j += 1
    return result + bus[i:] + tram[j:]
```

**How it works.** Each pointer shows the next unused time of its array. We always take the smaller one, and when they are equal we take it once and move both pointers. When one array ends, the rest of the other is already sorted, so we just attach it. This is the merge step of merge sort.

**Complexity:** Time **O(n + m)** · Space **O(n + m)**

</details>

---

[⬅️ Back to all problems](../../README.md)
