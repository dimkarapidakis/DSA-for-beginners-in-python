# 🔗 Linked List

A linked list is a chain of **nodes**. Each node stores a value and a reference to the next node. The list itself only remembers the first one, the **head**.

```text
head
 │
 ▼
[10] ──► [20] ──► [30] ──► None
```

A Python `list` keeps its elements side by side in memory, so it can jump straight to index 5. A linked list can't: its nodes may be anywhere, so to reach the 5th you have to walk through the first four. In exchange, adding at the front moves nothing.

## Operations

| Operation | Time | Why |
|---|:-:|---|
| Add at the front | O(1) | Change one reference |
| Add at the end | O(n) | Walk to the last node first |
| Search | O(n) | Check nodes one by one |
| Delete a value | O(n) | Finding it is slow, removing it is O(1) |

## The two key moves

**Add at the front.** The new node points to the old head, and *then* becomes the head. In the other order you lose the whole list.

```text
new ──► [10] ──► [20]          head = new
```

**Delete.** The node before it skips over it.

```text
[10] ──► [20] ──► [30]     becomes     [10] ─────────► [30]
```

## Code

See [`linked_list.py`](linked_list.py) and run it:

```bash
python data-structures/linear/linked-list/linked_list.py
```
```text
10 -> 20 -> 30 -> None
contains 20: True
10 -> 30 -> None
contains 20: False
```

## ⚠️ Common mistakes

- Moving `head` itself to walk the list. Use a separate variable (`current`), or you lose the start.
- Forgetting the empty list, where `head` is `None`.
- Forgetting that deleting the **head** is a special case: no node comes before it.

## When to use it

When you add and remove at the front all the time. For everything else in Python, a `list` is usually simpler and faster. Linked lists matter mostly because queues, trees and graphs are built on the same idea: *nodes that point to other nodes*.

---

[⬅️ Back to linear structures](../README.md)
