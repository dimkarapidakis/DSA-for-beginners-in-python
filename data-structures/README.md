# 🧱 Data Structures

A data structure is a **way to organise data so that some operations become fast**. No structure is the best at everything: each one makes something cheap and pays for it somewhere else.

## Categories

| Category | Idea | Inside |
|---|---|---|
| [Linear](linear) | Elements one after the other | [Linked list](linear/linked-list) · [Stack](linear/stack) · [Queue](linear/queue) |
| [Hash-based](hash-based) | The key itself tells you where to look | [Hash map](hash-based/hash-map) |
| [Hierarchical](hierarchical) | Parents and children | [Tree](hierarchical/tree) |

## What each one costs

| Structure | Add | Search | Remove | Good at |
|---|:-:|:-:|:-:|---|
| Python `list` | O(1) at the end* | O(n) | O(n) | Access by index in O(1) |
| Linked list | O(1) at the front | O(n) | O(n) | Adding and removing at the front |
| Stack | O(1)* | – | O(1) | Last in, first out |
| Queue | O(1) | – | O(1) | First in, first out |
| Hash map | O(1) average | O(1) average | O(1) average | Lookup by key |
| Binary search tree | O(h) | O(h) | O(h) | Keeping data sorted |

`h` is the height of the tree: about log n when it is balanced, up to n when it is not.
\* *Amortized*: once in a while Python has to move the list to a bigger place, but spread over many appends the cost is constant.

## How to choose

Ask **what you will do most often**. Find by key? Hash map. Need the newest item? Stack. The oldest? Queue. Sorted order while data keeps changing? Tree. Just walk through everything? A plain `list` is enough.

Each folder has a theory page and a `.py` file with the structure built from scratch.

---

[⬅️ Back to the main page](../README.md)
