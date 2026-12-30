# 20 · Undo Button

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Stack

## 📝 Problem

You are given a string `s` of pressed keys. A letter is written on the screen, and `<` **deletes the last letter** on the screen. Pressing `<` on an empty screen does nothing. Return the final text.

## 🔍 Examples

**Example 1:**
```text
Input:  s = "cax<t"
Output: "cat"
Explanation: The x is deleted.
```
**Example 2:**
```text
Input:  s = "a<<b"
Output: "b"
Explanation: The second < finds an empty screen.
```

## 📏 Constraints

- `0 <= len(s) <= 10^5`
- `s` consists of lowercase English letters and `<`.

## ✍️ Your turn

```python
def solve(s: str) -> str:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/20-undo-button/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

The letter you delete is always the one that was written last. Last in, first out: which data structure is that?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(s):
    stack = []
    for i in s:
        if i != "<":
            stack.append(i)
        elif len(stack) > 0:
            stack.pop()
    return "".join(stack)
```

**How it works.** The stack is the screen. A letter is pushed on top and `<` pops the top letter. We check that the stack is not empty first, because `pop()` on an empty list raises an error.

**Complexity:** Time **O(n)** · Space **O(n)**

</details>

---

[⬅️ Back to all problems](../../README.md)
