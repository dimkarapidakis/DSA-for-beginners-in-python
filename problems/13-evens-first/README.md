# 13 · Evens First

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Building arrays

## 📝 Problem

Given an integer array `nums`, return an array with all the **even** numbers first and all the **odd** numbers after them. Inside each group, the numbers must keep their **original order**.

## 🔍 Examples

**Example 1:**
```text
Input:  nums = [3, 8, 5, 2, 6]
Output: [8, 2, 6, 3, 5]
```
**Example 2:**
```text
Input:  nums = [1, 3]
Output: [1, 3]
```

## 📏 Constraints

- `0 <= len(nums) <= 10^4`
- `-10^4 <= nums[i] <= 10^4`

## ✍️ Your turn

```python
def solve(nums: list[int]) -> list[int]:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/13-evens-first/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

`i % 2 == 0` tells you if a number is even. You don't have to build the answer in one go: what if you collected each group separately?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(nums):
    evens = []
    odds = []
    for i in nums:
        if i % 2 == 0:
            evens.append(i)
        else:
            odds.append(i)
    return evens + odds
```

**How it works.** One pass puts every number in one of two lists. Because we append in the order we meet them, each group keeps its original order. In the end we join the two lists.

**Complexity:** Time **O(n)** · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
