# 15 · Missing House Number

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Math

## 📝 Problem

One side of a street has the even house numbers `2, 4, 6, ..., 2n`. You are given the array `houses` with all of them **except one**, in random order. Return the missing number.

## 🔍 Examples

**Example 1:**
```text
Input:  houses = [2, 8, 4]
Output: 6
Explanation: The street has the numbers 2, 4, 6, 8.
```
**Example 2:**
```text
Input:  houses = [2, 4]
Output: 6
Explanation: The missing number can also be the last one.
```

## 📏 Constraints

- `1 <= len(houses) <= 10^5`
- All values are different.

**🚀 Follow-up:** Can you solve it without sorting and without extra memory?

## ✍️ Your turn

```python
def solve(houses: list[int]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/15-missing-house-number/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

If you knew what the numbers *should* add up to, what would the difference tell you? Remember that `2 + 4 + ... + 2n = n * (n + 1)`.

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(houses):
    n = len(houses) + 1
    expected = n * (n + 1)
    for i in houses:
        expected -= i
    return expected
```

**How it works.** One house is missing, so the full street has `n = len(houses) + 1` houses and their sum is `n * (n + 1)`. Subtracting every number we do have leaves exactly the missing one.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
