# 📇 Indexes

To find "recursion" in a book, you don't read every page. You open the index at the back, which is sorted, and it tells you the page. A database index is the same thing.

## Without and with an index

```sql
SELECT * FROM people WHERE email = 'user70000@mail.com';
```

| | What the database does | Time |
|---|---|:-:|
| No index | Reads every row (*full scan*) | O(n) |
| With an index | Goes down a sorted tree | O(log n) |

```sql
CREATE INDEX idx_email ON people(email);
```

## What is inside

Usually a **B-tree**: a balanced [tree](../../data-structures/hierarchical/tree) where each node holds *many* keys instead of one. That makes it very short, so even with millions of rows a few steps are enough. This matters because each step may be a slow read from disk.

Because the keys are sorted, the index also helps with ranges (`age > 30`) and with `ORDER BY`.

## The price

An index is not free. It takes up space, and **every insert, update or delete has to update it too**. So we index the columns we search often, not all of them.

## Look before you guess

`EXPLAIN QUERY PLAN` shows what SQLite is going to do. `SCAN` means it reads everything, and `SEARCH ... USING INDEX` means it uses the index. (`COVERING INDEX` means the index alone had the whole answer, so the table was not even opened.)

## Code

See [`indexes.py`](indexes.py) and run it. It creates 100,000 rows and measures 100 searches before and after the index. The times will be different on your computer, but the gap should be large.

```bash
python databases/indexes/indexes.py
```
```text
without index
  plan: SCAN people
  100 searches: 292.81 ms
with index
  plan: SEARCH people USING COVERING INDEX idx_email (email=?)
  100 searches: 0.74 ms
```

## ⚠️ Common mistakes

- Changing the column inside the condition: `WHERE UPPER(email) = ...` can't use a normal index on `email`.
- Searching with `LIKE '%mail.com'`. The index is sorted by the *start* of the text, so it doesn't help.

---

[⬅️ Back to databases](../README.md)
