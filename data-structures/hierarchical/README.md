# 🌿 Hierarchical Structures

Here the data is not in a line. One element can lead to **many** others, like folders inside folders, a family tree, or the administrative levels *country → region → municipality*.

```text
        country
       /       \
   region     region
   /    \        \
 city  city     city
```

The gain is that each step down can **rule out a big part of the data**. In a balanced binary tree with 1,000,000 elements, you reach any of them in about 20 steps.

**Inside:** [Tree](tree), a binary search tree built from scratch, with traversals.

---

[⬅️ Back to data structures](../README.md)
