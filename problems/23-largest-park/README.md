# 23 · Largest Park

**Difficulty:** 🟠 Medium &nbsp;·&nbsp; **Topic:** Grid · DFS

## 📝 Problem

A city map is a grid where `1` is a green cell and `0` is a built cell. Green cells that touch **up, down, left or right** belong to the same park. Return the number of cells of the **largest park**, or `0` if there is no green cell.

## 🔍 Examples

**Example 1:**
```text
Input:  grid = [[1, 1, 0], [0, 1, 0], [1, 0, 0]]
Output: 3
Explanation: The cell at the bottom left touches the others only diagonally.
```
**Example 2:**
```text
Input:  grid = [[0, 0]]
Output: 0
```

## 📏 Constraints

- `1 <= rows, columns <= 100`
- `grid[r][c]` is `0` or `1`.

## ✍️ Your turn

```python
def solve(grid: list[list[int]]) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/23-largest-park/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

When you step on a green cell, explore everything connected to it before moving on. How do you avoid counting the same cell twice?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(grid):
    largest = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 1:
                size = 0
                grid[r][c] = 0
                stack = [(r, c)]
                while len(stack) > 0:
                    x, y = stack.pop()
                    size += 1
                    for nx, ny in [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]:
                        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 1:
                            grid[nx][ny] = 0
                            stack.append((nx, ny))
                if size > largest:
                    largest = size
    return largest
```

**How it works.** Every time we meet a green cell, a depth-first search with a stack visits the whole park and counts its cells. A cell turns into `0` the moment it enters the stack, so it can never be counted twice.

Note: this version changes `grid` in place.

**Complexity:** Time **O(rows · columns)** · Space **O(rows · columns)**

</details>

---

[⬅️ Back to all problems](../../README.md)
