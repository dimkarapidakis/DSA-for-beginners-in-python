# 🗂️ Hash Map

A hash map stores **key → value** pairs and finds a value from its key in O(1) on average. Python's `dict` is a hash map.

## How it works

1. There is a list with a fixed number of **buckets**.
2. A **hash function** turns the key into a number, and `% size` turns that into a valid bucket.
3. The pair is stored in that bucket.

The code here uses a simple hash function that you can check by hand: add up the character codes.

```text
"ab" ──► 97 + 98 = 195 ──► 195 % 5 = 0 ──► bucket 0
```

## Collisions

`"ab"` and `"ba"` have the same letters, so the same sum and the same bucket. This is a **collision**, and it can't be avoided completely: there are more possible keys than buckets. One solution is **chaining**, where each bucket is a small list.

```text
bucket 0: [["ab", 1], ["ba", 2]]
bucket 1: []
bucket 2: []
bucket 3: []
bucket 4: [["c", 3]]
```

To find `"ba"`, go to bucket 0 and compare the keys there. That's why the key is stored next to the value.

## Operations

| Operation | Average | Worst case |
|---|:-:|:-:|
| Put | O(1) | O(n) |
| Get | O(1) | O(n) |
| Remove | O(1) | O(n) |

The worst case is when all keys land in the same bucket, and the map turns into a slow list. Real hash maps avoid it with a better hash function and by **growing** when they get too full. (Python's `dict` also handles collisions differently: it looks for another free position instead of chaining.)

## Code

See [`hash_map.py`](hash_map.py) and run it:

```bash
python data-structures/hash-based/hash-map/hash_map.py
```
```text
bucket 0 [['ab', 1], ['ba', 2]]
bucket 1 []
bucket 2 []
bucket 3 []
bucket 4 [['c', 3]]
get ba: 2
get ba after update: 50
get ab after remove: None
```

## ⚠️ Common mistakes

- Reading a key that isn't there: `d[key]` raises a `KeyError`. Check with `in`, or use `d.get(key)`.
- Using a list as a key. Use a tuple instead.
- Writing `if x in some_list` inside a loop. It is O(n) every time, while a `set` is O(1) on average.

**Practice:** [07 · Character Frequency](../../../problems/07-character-frequency) · [10 · Find Pair Indices](../../../problems/10-find-pair-indices) · [17 · First Solo Visitor](../../../problems/17-first-solo-visitor)

---

[⬅️ Back to hash-based structures](../README.md)
