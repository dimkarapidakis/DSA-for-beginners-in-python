# #️⃣ Hash-based Structures

In a list, you find something by **searching**. In a hash-based structure, you find it by **calculating where it must be**. A *hash function* turns the key into a number, and the number is the position.

```text
"Athens" ──► hash function ──► 3 ──► look in position 3
```

This is why looking something up takes O(1) on average, no matter how much data you have.

| In Python | Stores | Example |
|---|---|---|
| `dict` | key → value | `{"Athens": 210}` |
| `set` | only keys | `{"Athens", "Volos"}` |

Keys must be **hashable**, which in practice means they can't change: numbers, strings and tuples of these are fine, lists are not.

**Inside:** [Hash map](hash-map), built from scratch.

---

[⬅️ Back to data structures](../README.md)
