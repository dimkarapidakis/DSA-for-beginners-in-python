# 19 · Fair Cuts

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Prefix sums

## 📝 Problem

You cut the array `nums` at one point, into a left part and a right part. Both parts must have **at least one element**. A cut is **fair** if the two parts have the same sum. Return the number of fair cuts.

## 🔍 Examples

**Example 1:**
```text
Input:  nums = [1, 2, 3]
Output: 1
Explanation: [1, 2] and [3] both add up to 3.
```
**Example 2:**
```text
Input:  nums = [0, 0, 0]
Output: 2
```

## 📏 Constraints

- `1 <= len(nums) <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## ✍️ Your turn

```python
def solve(nums: list[int]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/19-fair-cuts/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

If you know the total and the sum of the left part, you already know the sum of the right part.

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(nums):
    total = 0
    for i in nums:
        total += i

    left = 0
    count = 0
    for i in range(len(nums)-1):
        left += nums[i]
        if left == total - left:
            count += 1
    return count
```

**How it works.** `left` is a running sum, as in problem 04. The right part is always `total - left`, so each cut is checked in one step. The loop stops before the last element, because the right part can't be empty.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
