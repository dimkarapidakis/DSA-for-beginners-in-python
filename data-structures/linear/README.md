# ➡️ Linear Structures

The elements form a line: each one has at most one before it and one after it. What changes from one structure to the next is **where you are allowed to add and remove**.

```text
Linked list   add / remove anywhere, but you have to walk there
Stack         add and remove at the same end        (last in, first out)
Queue         add at the back, remove at the front  (first in, first out)
```

| Structure | Everyday example | In Python |
|---|---|---|
| [Linked list](linked-list) | A treasure hunt: each clue leads to the next | Built with your own class |
| [Stack](stack) | A pile of plates | `list` with `append()` / `pop()` |
| [Queue](queue) | A line at the bakery | `collections.deque` |

**Suggested order:** linked list → stack → queue. The queue here is built out of linked nodes.

---

[⬅️ Back to data structures](../README.md)
