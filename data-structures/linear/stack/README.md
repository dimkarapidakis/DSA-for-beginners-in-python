# 🥞 Stack

A stack is a pile: you add on top and you take from the top. The last element in is the first one out (**LIFO**).

```text
push(3)            pop() -> 3

│ 3 │ ◄── top
│ 2 │              │ 2 │ ◄── top
│ 1 │              │ 1 │
└───┘              └───┘
```

## Operations

| Operation | What it does | Time |
|---|---|:-:|
| `push` | Add on top | O(1) amortized |
| `pop` | Remove the top and return it | O(1) |
| `peek` | Look at the top without removing it | O(1) |
| `is_empty` | Is there anything left? | O(1) |

A Python `list` already works as a stack: `append()` is push, `pop()` is pop and `[-1]` is peek. The end of the list is the top, because adding and removing there moves nothing else.

## Where you meet it

- The **undo** button and the back button of a browser
- **Function calls:** Python keeps the running functions in a stack. Endless recursion fills it, and you get a `RecursionError`
- Matching **brackets**, as in the example below
- **Depth-first search**

## Example: matching brackets

Push every opening bracket. When a closing one comes, it must match the one on top, because the bracket that opened **last** has to close **first**.

```text
"([)]"
(   push        stack: (
[   push        stack: ( [
)   top is [    no match, so the answer is False
```

## Code

See [`stack.py`](stack.py) and run it:

```bash
python data-structures/linear/stack/stack.py
```
```text
pop:  3
peek: 2
([]) balanced: True
([)] balanced: False
((   balanced: False
```

## ⚠️ Common mistakes

- Popping from an empty stack. Always check first.
- In the bracket problem, forgetting to check at the end that the stack is **empty**: `"(("` has no mismatch, but it is still wrong.

**Practice:** [20 · Undo Button](../../../problems/20-undo-button) · [21 · Next Taller Building](../../../problems/21-next-taller-building)

---

[⬅️ Back to linear structures](../README.md)
