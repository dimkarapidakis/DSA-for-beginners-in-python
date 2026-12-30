# 14 · Sticky Keys

**Difficulty:** 🟢 Easy &nbsp;·&nbsp; **Topic:** Strings

## 📝 Problem

The keys of a keyboard get stuck, so one press may write the same letter many times in a row. Given the typed string `s`, return it with every **run of equal consecutive letters reduced to a single letter**.

## 🔍 Examples

**Example 1:**
```text
Input:  s = "ppythoonnn"
Output: "python"
```
**Example 2:**
```text
Input:  s = "abab"
Output: "abab"
Explanation: Equal letters that are not next to each other stay.
```

## 📏 Constraints

- `0 <= len(s) <= 10^5`
- `s` consists only of lowercase English letters.

## ✍️ Your turn

```python
def solve(s: str) -> str:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/14-sticky-keys/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

Keep a letter only if it is different from the last letter you kept. What do you compare the very first letter with?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(s):
    result = []
    for i in s:
        if len(result) == 0 or i != result[-1]:
            result.append(i)
    return "".join(result)
```

**How it works.** `result[-1]` is the last letter we kept. A new letter is added only when it differs from it. The check `len(result) == 0` handles the first letter. We collect letters in a list and join them once at the end, because adding to a string inside a loop may copy it every time.

**Complexity:** Time **O(n)** · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
