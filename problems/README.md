# 📋 Problems

Small LeetCode-style problems, ordered roughly from easy to medium. The full table with links is on the [main page](../README.md#-problems).

## How to attack a problem

1. **Read the examples first.** Solve one by hand, on paper. The steps your hand follows are usually the algorithm.
2. **Write the simplest thing that works**, even with two loops. A slow correct answer beats a fast wrong one.
3. **Test the edges:** empty input, one element, all equal, negative numbers, no answer.
4. **Then look for wasted work.** Are you adding or searching for the same thing again and again?

## Which tool fits?

| The problem says... | Try | Practice |
|---|---|---|
| "largest", "count", "longest run" | One loop with a variable that remembers | 01, 02, 11, 12 |
| "sum up to here", "split into equal sums" | Prefix sums | 04, 19 |
| "`k` consecutive elements" | Sliding window | 18 |
| "from both ends", "two sorted arrays" | [Two pointers](../algorithms/two-pointers) | 05, 06, 25 |
| "seen before", "how many times", "in common" | [Hash map](../data-structures/hash-based/hash-map) or set | 07, 08, 10, 16, 17 |
| "undo", "most recent", "next greater" | [Stack](../data-structures/linear/stack) | 20, 21 |
| "wait in line", "first come, first served" | [Queue](../data-structures/linear/queue) | 22 |
| "sorted", "first value that is at least..." | [Binary search](../algorithms/binary-search) | 24 |
| "grid", "connected", "shortest way out" | [BFS / DFS](../algorithms/maze) | 23 |

---

[⬅️ Back to the main page](../README.md)
