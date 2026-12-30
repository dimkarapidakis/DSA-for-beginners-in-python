# 🌳 Tree

A tree is made of nodes, and each node points to its **children**. In a **binary** tree every node has at most two.

```text
            50            ◄── root
          /    \
        30      70
       /  \    /  \
     20   40  60   80     ◄── leaves (no children)
```

| Word | Meaning |
|---|---|
| Root | The top node, the only one without a parent |
| Leaf | A node without children |
| Height | Number of levels. Here it is 3 |
| Subtree | A node together with everything below it |

## Binary Search Tree (BST)

A BST adds one rule: for **every** node, everything on the left is smaller and everything on the right is bigger. So a search never has to look at both sides.

```text
Find 60:   60 > 50, go right  →  60 < 70, go left  →  found in 3 steps
```

| Operation | Balanced | Worst case |
|---|:-:|:-:|
| Insert | O(log n) | O(n) |
| Search | O(log n) | O(n) |
| Visit all nodes | O(n) | O(n) |

The worst case appears when you insert values that are already sorted (10, 20, 30, ...). Every node goes to the right and the tree becomes a linked list. *Self-balancing* trees, such as AVL and red-black, fix this automatically.

## Traversals: how to visit every node

- **In-order** (left, node, right): in a BST it gives the values **sorted**.
- **Level-order**: level by level, using a [queue](../../linear/queue).

In-order is written with **recursion**: a function that calls itself on the left and right subtree. It stops when there is no node, and that is the *base case*.

## Code

See [`tree.py`](tree.py) and run it:

```bash
python data-structures/hierarchical/tree/tree.py
```
```text
in-order:    [20, 30, 40, 50, 60, 70, 80]
level-order: [50, 30, 70, 20, 40, 60, 80]
contains 60: True
contains 65: False
```

## ⚠️ Common mistakes

- Forgetting the base case `if node is None`, which leads to an error on the first leaf.
- Checking the BST rule only between a parent and its children. It must hold for the **whole** subtree.

---

[⬅️ Back to hierarchical structures](../README.md)
