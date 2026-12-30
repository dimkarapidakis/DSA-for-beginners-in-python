# 🧩 DSA for Beginners in Python

Short, beginner-friendly problems, together with simple theory on **data structures, algorithms, math and databases**. The goal is to build the habit of **thinking in loops, indices, pointers and lookups**, and then to see what is built on top of them.

Every problem has a ready-to-run practice file that checks your answer, a hint if you get stuck, and a hidden solution with an explanation.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Problems](https://img.shields.io/badge/problems-25-blue)
![Level](https://img.shields.io/badge/level-beginner-brightgreen)
![Dependencies](https://img.shields.io/badge/dependencies-none-lightgrey)
[![Stars](https://img.shields.io/github/stars/dimkarapidakis/DSA-for-beginners-in-python?style=social)](https://github.com/dimkarapidakis/DSA-for-beginners-in-python/stargazers)

---

## 🗺️ What's inside

| Folder | What you will find |
|---|---|
| ➗ [math](math) | [GCD](math/gcd) · [Prime numbers](math/prime-numbers) · [Fast power](math/fast-power) |
| 🧱 [data-structures](data-structures) | [Linked list](data-structures/linear/linked-list) · [Stack](data-structures/linear/stack) · [Queue](data-structures/linear/queue) · [Hash map](data-structures/hash-based/hash-map) · [Tree](data-structures/hierarchical/tree) |
| ⚙️ [algorithms](algorithms) | [Bubble sort](algorithms/bubble-sort) · [Merge sort](algorithms/merge-sort) · [Binary search](algorithms/binary-search) · [Two pointers](algorithms/two-pointers) · [Maze](algorithms/maze) |
| 🗄️ [databases](databases) | [Queries](databases/queries) · [Joins](databases/joins) · [Indexes](databases/indexes) |
| 📋 [problems](problems) | 25 problems to solve yourself |

Every folder has a theory page, and every topic has a short Python file you can run.

---

## 🚀 How to use this repo

1. **Clone it**
   ```bash
   git clone https://github.com/dimkarapidakis/DSA-for-beginners-in-python.git
   cd DSA-for-beginners-in-python
   ```
2. **Pick a problem** from the table below and read its page.
3. **Open `practice.py`** in that folder and write your code inside `solve()`.
4. **Run it**
   ```bash
   python problems/01-find-maximum/practice.py
   ```
   Every ✅ is a passed test. Fix the ❌ ones and run again.
   ```text
   ✅ solve([3, 7, 2, 9, 4]) -> 9 | expected 9
   ❌ solve([-5, -2, -8]) -> 0 | expected -2
   ```
5. **Stuck?** Open the 💡 hint on the problem page. Still stuck after a real attempt? Open the ✅ solution.

> **Try before you peek.** You learn far more from 20 minutes of struggling than from 2 minutes of reading a solution.

---

## 📋 Problems

| # | Problem | Difficulty | Topic | Solution |
|:-:|---|:-:|---|:-:|
| 01 | [Find Maximum](problems/01-find-maximum) | 🟢 Easy | Linear scan | ✅ |
| 02 | [Count Target](problems/02-count-target) | 🟢 Easy | Counting | ✅ |
| 03 | [First Index of Target](problems/03-first-index-of-target) | 🟢 Easy | Linear search | ✅ |
| 04 | [Running Sum](problems/04-running-sum) | 🟢 Easy | Prefix sums | ✅ |
| 05 | [Reverse Array](problems/05-reverse-array) | 🟢 Easy | Two pointers | ✅ |
| 06 | [Valid Palindrome](problems/06-valid-palindrome) | 🟢 Easy | Two pointers · Strings | ✅ |
| 07 | [Character Frequency](problems/07-character-frequency) | 🟢 Easy | Hash maps | ✅ |
| 08 | [Contains Duplicate](problems/08-contains-duplicate) | 🟢 Easy | Sets | ✅ |
| 09 | [Pair Exists](problems/09-pair-exists) | 🟢 Easy | Brute force → Sets | ✅ |
| 10 | [Find Pair Indices](problems/10-find-pair-indices) | 🟡 Easy+ | Hash maps | ✅ |
| 11 | [Longest Dry Spell](problems/11-longest-dry-spell) | 🟢 Easy | Counting | ✅ |
| 12 | [Count Hilltops](problems/12-count-hilltops) | 🟢 Easy | Neighbours in an array | ✅ |
| 13 | [Evens First](problems/13-evens-first) | 🟢 Easy | Building arrays | ✅ |
| 14 | [Sticky Keys](problems/14-sticky-keys) | 🟢 Easy | Strings | ✅ |
| 15 | [Missing House Number](problems/15-missing-house-number) | 🟢 Easy | Math | ✅ |
| 16 | [Shared Stations](problems/16-shared-stations) | 🟢 Easy | Sets | ✅ |
| 17 | [First Solo Visitor](problems/17-first-solo-visitor) | 🟢 Easy | Hash maps | ✅ |
| 18 | [Cheapest Stay](problems/18-cheapest-stay) | 🟡 Easy+ | Sliding window | ✅ |
| 19 | [Fair Cuts](problems/19-fair-cuts) | 🟡 Easy+ | Prefix sums | ✅ |
| 20 | [Undo Button](problems/20-undo-button) | 🟡 Easy+ | Stack | ✅ |
| 21 | [Next Taller Building](problems/21-next-taller-building) | 🟠 Medium | Monotonic stack | ✅ |
| 22 | [Ticket Line](problems/22-ticket-line) | 🟡 Easy+ | Queue | ✅ |
| 23 | [Largest Park](problems/23-largest-park) | 🟠 Medium | Grid · DFS | ✅ |
| 24 | [First Big Enough Parcel](problems/24-first-big-enough-parcel) | 🟡 Easy+ | Binary search | ✅ |
| 25 | [Merge Timetables](problems/25-merge-timetables) | 🟡 Easy+ | Two pointers | ✅ |

✅ = solution published. More problems are added regularly, so ⭐ star the repo to follow along.

---

## 📁 Structure

```text
math/                     ← one folder per topic
data-structures/
├── linear/               ← linked list, stack, queue
├── hash-based/           ← hash map
└── hierarchical/         ← tree
algorithms/
databases/
problems/
└── 01-find-maximum/
    ├── README.md         ← problem, examples, constraints, hint and hidden solution
    └── practice.py       ← write your answer here and run it
```

## 🧠 Rules of the game

- No built-ins that solve the whole problem for you (`max()`, `.count()`, `.index()`, `reversed()`, `[::-1]`, `Counter`…), unless the problem says otherwise.
- Think about **edge cases**: one element, negative numbers, a target that isn't there, repeated values.
- After solving, ask yourself: *how many times does my loop run?* That is the time complexity. Then look at the 🚀 follow-up, if there is one.
