# 🔢 Prime Numbers

A prime is a number bigger than 1 that is divided only by 1 and itself: 2, 3, 5, 7, 11, ...

## Is one number prime?

Try to divide it by 2, 3, 4, ... You can stop at **√n**. If `n = a · b`, then `a` and `b` can't both be bigger than √n, because their product would be bigger than `n`. So if there is a divisor, a small one exists.

For n = 1,000,003 that is about 1,000 checks instead of 1,000,000. Time: **O(√n)**.

## All primes up to n: the Sieve of Eratosthenes

Instead of testing each number, **cross out the multiples** of every prime. What is left is prime.

```text
2  3  4  5  6  7  8  9  10  11  12
2  3  ✗  5  ✗  7  ✗  9  ✗   11  ✗      multiples of 2
2  3  ✗  5  ✗  7  ✗  ✗  ✗   11  ✗      multiples of 3
```

- Start crossing out from `i · i`. Smaller multiples, like `i · 2`, were already crossed out by a smaller prime.
- For the same reason, you can stop when `i · i > n`.

Time **O(n log log n)**, which is almost linear. Space **O(n)**.

## Code

See [`primes.py`](primes.py) and run it:

```bash
python math/prime-numbers/primes.py
```
```text
49 is prime: False
1000003 is prime: True
primes up to 30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

## ⚠️ Common mistakes

- Calling 1 a prime. It isn't.
- Stopping *before* √n. For 49 you must check 7 as well, so the condition is `i * i <= n`, with `<=`.

---

[⬅️ Back to math](../README.md)
