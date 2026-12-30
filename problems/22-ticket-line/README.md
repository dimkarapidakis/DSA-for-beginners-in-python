# 22 · Ticket Line

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Queue

## 📝 Problem

People stand in a line and person `i` wants `tickets[i]` tickets. The person in front buys **one** ticket. If they need more, they go to the **back of the line**, otherwise they leave. Return the indices of the people **in the order they leave**.

## 🔍 Examples

**Example 1:**
```text
Input:  tickets = [2, 1, 3]
Output: [1, 0, 2]
Explanation: Person 1 leaves first, then person 0, then person 2.
```
**Example 2:**
```text
Input:  tickets = [1, 1]
Output: [0, 1]
```

## 📏 Constraints

- `1 <= len(tickets) <= 100`
- `1 <= tickets[i] <= 100`

## ✍️ Your turn

```python
def solve(tickets: list[int]) -> list[int]:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/22-ticket-line/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Simulate it. Take from the front, add to the back. `collections.deque` does both in O(1).

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
from collections import deque


def solve(tickets):
    line = deque(range(len(tickets)))
    result = []
    while len(line) > 0:
        person = line.popleft()
        tickets[person] -= 1
        if tickets[person] == 0:
            result.append(person)
        else:
            line.append(person)
    return result
```

**How it works.** The queue holds the indices of the people in line. The front person buys one ticket and either leaves, so they go in the answer, or joins the back again.

Note: this version changes `tickets` in place.

**Complexity:** Time **O(t)** for t tickets in total · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
