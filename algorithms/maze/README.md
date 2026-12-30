# 🧭 Maze

Find the **shortest way** from the start to the exit of a maze, moving up, down, left or right. The maze is a grid where `0` is open and `1` is a wall.

## The idea: Breadth-First Search (BFS)

Imagine pouring water at the start. After 1 second it covers all cells at distance 1, after 2 seconds those at distance 2, and so on. The first time the water touches the exit, it has followed a shortest path.

```text
S = start, # = wall, the numbers are the distance from S

S 1 2
# # 3
6 5 4
```

This order of visiting is what a [queue](../../data-structures/linear/queue) gives you: cells found first are explored first.

1. Put the start in the queue.
2. Take the front cell. If it is the exit, stop.
3. Add each open neighbour you haven't visited, and remember **which cell you came from**.
4. If the queue empties, there is no way out.

Step 3 gives you the route: from the exit, follow "came from" back to the start and reverse it.

## BFS or DFS?

| | BFS | DFS |
|---|---|---|
| Uses | Queue | [Stack](../../data-structures/linear/stack) or recursion |
| Explores | In all directions, layer by layer | One path to its end, then goes back |
| Shortest path? | **Yes**, if every step costs the same | Not guaranteed |
| Good for | Shortest route | Checking if things are connected, finding regions |

If steps have different costs, such as roads of different length, you need **Dijkstra's algorithm**, which is the next step after BFS.

## Complexity

Time and space **O(rows · columns)**, because each cell enters the queue at most once.

## Code

See [`maze.py`](maze.py) and run it (`*` is the path):

```bash
python algorithms/maze/maze.py
```
```text
* * * # .
# # * # .
. . * * *
. # # # *
. . . # *
steps: 8
```

## ⚠️ Common mistakes

- Marking a cell as visited when it *leaves* the queue instead of when it *enters*. The same cell gets added many times.
- Forgetting the borders. In Python, `grid[-1]` is not an error: it is the last row, so you silently jump to the other side.

**Practice:** [23 · Largest Park](../../problems/23-largest-park)

---

[⬅️ Back to algorithms](../README.md)
