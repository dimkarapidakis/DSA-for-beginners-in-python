# 🚶 Queue

A queue is a line of people: you join at the back and you are served at the front. The first in is the first out (**FIFO**).

```text
dequeue ◄── [Anna] ◄── [Bob] ◄── [Chris] ◄── enqueue
             front                 back
```

## Operations

| Operation | What it does | Time |
|---|---|:-:|
| `enqueue` | Add at the back | O(1) |
| `dequeue` | Remove from the front and return it | O(1) |
| `is_empty` | Is there anyone left? | O(1) |

## Why not a plain list?

`list.pop(0)` works, but it is **O(n)**: when the first element leaves, all the others move one position to the left. Two solutions:

1. **Linked nodes** with a reference to both ends, which is what [`queue_linked.py`](queue_linked.py) does.
2. **`collections.deque`**, which is what you should use in real code:

```python
from collections import deque

line = deque()
line.append("Anna")      # enqueue
line.popleft()           # dequeue
```

## Where you meet it

- Print jobs, support tickets, anything served in order of arrival
- **Breadth-first search**, which finds the [shortest way out of a maze](../../../algorithms/maze)

## Code

```bash
python data-structures/linear/queue/queue_linked.py
```
```text
served: Anna
served: Bob
served: Chris
empty line gives: None
```

## ⚠️ Common mistakes

- When the last element leaves, `back` must become `None` too. Otherwise it still points to a node that is gone.
- Naming your own file `queue.py`. Python has a module with that name, and your file would hide it. That is why this one is called `queue_linked.py`.

**Practice:** [22 · Ticket Line](../../../problems/22-ticket-line)

---

[⬅️ Back to linear structures](../README.md)
