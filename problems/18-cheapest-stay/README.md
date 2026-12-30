# 18 · Cheapest Stay

**Difficulty:** 🟡 Easy+ &nbsp;·&nbsp; **Topic:** Sliding window

## 📝 Problem

`prices[i]` is the price of a hotel room on night `i`. You want to stay for exactly `k` **consecutive** nights. Return the lowest total price you can pay.

## 🔍 Examples

**Example 1:**
```text
Input:  prices = [40, 10, 20, 30, 15], k = 2
Output: 30
Explanation: Nights 1 and 2 cost 10 + 20 = 30.
```
**Example 2:**
```text
Input:  prices = [5, 5, 5], k = 3
Output: 15
```

## 📏 Constraints

- `1 <= k <= len(prices) <= 10^5`
- `1 <= prices[i] <= 10^4`

**🚀 Follow-up:** Adding `k` numbers for every start is O(n·k). Can you do it in O(n)?

## ✍️ Your turn

```python
def solve(prices: list[int], k: int) -> int:
```

Open [`practice.py`](practice.py), write your code inside `solve()`, and run:

```bash
python problems/18-cheapest-stay/practice.py
```

<details>
<summary><b>💡 Hint</b> (click to open)</summary>

<br>

When the window moves one night to the right, only two things change: one night enters and one night leaves. Do you need to add everything again?

</details>

<details>
<summary><b>✅ Solution</b> (try it yourself first!)</summary>

<br>

```python
def solve(prices, k):
    window = 0
    for i in range(k):
        window += prices[i]

    cheapest = window
    for i in range(k, len(prices)):
        window += prices[i] - prices[i-k]
        if window < cheapest:
            cheapest = window
    return cheapest
```

**How it works.** First we add up the first `k` nights. Then the window slides: night `i` enters and night `i-k` leaves, so the new total takes one step instead of `k`. We keep the smallest total we meet.

**Complexity:** Time **O(n)** · Space **O(1)**

</details>

---

[⬅️ Back to all problems](../../README.md)
