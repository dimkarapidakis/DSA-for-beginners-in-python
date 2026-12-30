# ➗ Math

You don't need advanced math to start with algorithms, but a few ideas appear all the time. They also show something important: **a bit of math can replace a lot of computing**.

## Inside

| Topic | Question it answers | Time |
|---|---|:-:|
| [Greatest common divisor](gcd) | What is the biggest number that divides both? | O(log min(a, b)) |
| [Prime numbers](prime-numbers) | Which numbers up to n are prime? | O(n log log n) |
| [Fast power](fast-power) | How do I compute aⁿ without n multiplications? | O(log n) |

## The basics you will use everywhere

**Division and remainder**

```python
17 // 5    # 3, the whole part
17 % 5     # 2, the remainder
```

- `n % 2 == 0` → `n` is even
- `n % 10` → last digit, `n // 10` → the number without its last digit
- `(i + 1) % n` → the next position in a circle of `n` positions

**Useful sums**

| Sum | Formula |
|---|---|
| 1 + 2 + ... + n | n(n + 1) / 2 |
| 2 + 4 + ... + 2n | n(n + 1) |
| 1 + 2 + 4 + ... + 2ⁿ | 2ⁿ⁺¹ − 1 |

The first one is why two nested loops over all pairs are O(n²): there are n(n − 1) / 2 pairs.

**Logarithm.** log₂ n answers: *how many times can I halve n until I reach 1?* For 1,000,000 it is about 20.

**Practice:** [15 · Missing House Number](../problems/15-missing-house-number)

---

[⬅️ Back to the main page](../README.md)
