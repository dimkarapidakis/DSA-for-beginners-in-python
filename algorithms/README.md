# ⚙️ Algorithms

An algorithm is a list of clear steps that turns an input into the right output and **always finishes**. For the same problem there are usually many, and what separates them is how much work they do as the data grows.

## Big O in two minutes

Big O describes **how the number of steps grows** with the size `n` of the input. It ignores constants: `3n + 5` steps is simply O(n).

| Big O | Name | Steps for n = 1,000 | Example |
|---|---|--:|---|
| O(1) | Constant | 1 | Reading `nums[5]` |
| O(log n) | Logarithmic | ~10 | Binary search |
| O(n) | Linear | 1,000 | One loop |
| O(n log n) | Linearithmic | ~10,000 | Merge sort |
| O(n²) | Quadratic | 1,000,000 | Two nested loops, bubble sort |

**How to find it:** loops one after the other are added, and the biggest wins. Loops inside each other are multiplied. If every step cuts the data in half, it is log n.

**Space complexity** is the same idea for the extra memory you use.

## Inside

| Algorithm | Solves | Time | Extra space |
|---|---|:-:|:-:|
| [Bubble sort](bubble-sort) | Sorting, the simple way | O(n²) | O(1) |
| [Merge sort](merge-sort) | Sorting, the fast way | O(n log n) | O(n) |
| [Binary search](binary-search) | Finding a value in sorted data | O(log n) | O(1) |
| [Two pointers](two-pointers) | Pairs and in-place changes | O(n) | O(1) |
| [Maze (BFS)](maze) | Shortest path in a grid | O(rows · columns) | O(rows · columns) |

**Suggested order:** as in the table. Each folder has a theory page and a `.py` file you can run and change.

---

[⬅️ Back to the main page](../README.md)
