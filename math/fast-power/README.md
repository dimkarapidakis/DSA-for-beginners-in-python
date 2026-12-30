# ⚡ Fast Power

To compute 3¹³ you could multiply 13 times. Or you could notice that:

> 3¹³ = 3⁸ · 3⁴ · 3¹

because 13 = 8 + 4 + 1, which is `1101` in binary. And each of 3¹, 3², 3⁴, 3⁸ is just the **square of the previous one**.

## Step by step

Look at the exponent. If it is odd, multiply the result by the current base. Then square the base and halve the exponent.

```text
exponent   base    result
13 (odd)   3       1 · 3 = 3
6          9       3
3 (odd)    81      3 · 81 = 243
1 (odd)    6561    243 · 6561 = 1594323
0          stop
```

Four rounds instead of 13. For an exponent of 1,000,000 it is 20 rounds.

## Complexity

**O(log n)** multiplications, because the exponent is halved every time. Space **O(1)** variables. (With huge results, each multiplication also gets slower, because the numbers themselves have many digits.)

It is the same idea as [binary search](../../algorithms/binary-search): **halving makes big problems small**.

## Code

See [`fast_power.py`](fast_power.py) and run it:

```bash
python math/fast-power/fast_power.py
```
```text
exponent 13 | base 3 | result 1
exponent 6 | base 9 | result 3
exponent 3 | base 81 | result 3
exponent 1 | base 6561 | result 243
3 to the 13th: 1594323
```

In real code, use `base ** exponent`, or `pow(base, exponent, m)` when you only need the remainder with `m`. That last one is used a lot in cryptography.

---

[⬅️ Back to math](../README.md)
