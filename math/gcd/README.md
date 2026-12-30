# 🤝 Greatest Common Divisor

The GCD of two numbers is the biggest number that divides both. For 48 and 18 it is 6.

## The slow way

Try every number from 1 up to the smaller of the two. It works, but it is O(min(a, b)).

## Euclid's algorithm

It is more than 2,000 years old and rests on one fact:

> gcd(a, b) = gcd(b, a % b)

**Why?** Write `a = q·b + r`, where `r = a % b`. Any number that divides `a` and `b` also divides `r = a − q·b`. And any number that divides `b` and `r` also divides `a`. The two pairs have the same common divisors, so the biggest is the same too.

```text
gcd(48, 18)    48 % 18 = 12
gcd(18, 12)    18 % 12 = 6
gcd(12, 6)     12 % 6  = 0
gcd(6, 0)      stop, the answer is 6
```

## Least common multiple

The LCM is the smallest number that both divide. If one bus passes every 12 minutes and another every 18, and they are here together now, they meet again after lcm(12, 18) = 36 minutes.

> lcm(a, b) = a · b / gcd(a, b)

## Complexity

Time **O(log min(a, b))**, because the numbers at least halve every two steps. Space **O(1)**.

## Code

See [`gcd.py`](gcd.py) and run it:

```bash
python math/gcd/gcd.py
```
```text
48 % 18 = 12
18 % 12 = 6
12 % 6 = 0
gcd of 48 and 18: 6
12 % 18 = 12
18 % 12 = 6
12 % 6 = 0
lcm of 12 and 18: 36
```

In real code, use `math.gcd()`.

---

[⬅️ Back to math](../README.md)
