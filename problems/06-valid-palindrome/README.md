# 06 · Valid Palindrome

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Two pointers · Strings

## 📝 Problem

Given a string `s`, return `True` if `s` reads the same from left to right as from right to left, otherwise return `False`.

You may not use `[::-1]`.

## 🔍 Examples

**Example 1:**
```text
Input:  s = "radar"
Output: True
```
**Example 2:**
```text
Input:  s = "hello"
Output: False
Explanation: Reversed, it reads "olleh".
```
**Example 3:**
```text
Input:  s = "a"
Output: True
```

## 📏 Constraints

- `1 <= len(s) <= 10^5`
- `s` consists only of lowercase English letters.

## ✍️ Your turn

```python
def solve(s: str) -> bool:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/06-valid-palindrome/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

This is problem 05 again, but instead of swapping you only compare. The moment one pair doesn't match, you already know the answer.

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(s):
    left = 0
    right = len(s)-1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True
```

**How it works.** Two pointers start at both ends and compare their characters while walking toward the middle. The first pair that doesn't match returns `False` right away. If the pointers meet without a mismatch, the string is a palindrome.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
