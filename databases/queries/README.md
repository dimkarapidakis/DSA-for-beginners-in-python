# 🔎 Queries

A query is a question to the database. Most of them have this shape:

```sql
SELECT   region, COUNT(*)      -- which columns
FROM     cities                -- from which table
WHERE    population > 100000   -- which rows
GROUP BY region                -- one result per group
HAVING   COUNT(*) > 1          -- which groups
ORDER BY region;               -- in which order
```

Only `SELECT` is always needed, and almost always `FROM`.

## If you think in Python

| SQL | Python idea |
|---|---|
| `WHERE` | An `if` inside a loop |
| `ORDER BY` | `sorted()` |
| `COUNT`, `SUM`, `AVG`, `MAX` | A variable that is updated in a loop |
| `GROUP BY` | A `dict` with one entry per group, like [problem 07](../../problems/07-character-frequency) |

## WHERE or HAVING?

`WHERE` filters **rows, before** grouping. `HAVING` filters **groups, after** it. "Cities above 100,000" is `WHERE`, "regions with more than one city" is `HAVING`.

## Never build a query by gluing text

```python
db.execute("SELECT * FROM cities WHERE name = '" + name + "'")   # dangerous
db.execute("SELECT * FROM cities WHERE name = ?", (name,))       # correct
```

In the first version, a user can type SQL instead of a name and run their own commands. This is called **SQL injection**. With `?`, the value is always treated as plain data.

## Code

See [`queries.py`](queries.py) and run it:

```bash
python databases/queries/queries.py
```
```text
Cities above 100000, biggest first:
  ('Riverton', 320000)
  ('Porto Blu', 210000)
  ('Lakeside', 150000)
Cities and total population per region:
  ('North', 3, 560000)
  ('South', 2, 250000)
Regions with more than 2 cities:
  ('North', 3)
Search with a safe parameter:
  ('Sandbay', 'South')
```

## ⚠️ Common mistakes

- Expecting a certain order without `ORDER BY`. The database doesn't promise any.
- Writing `= NULL`. Nothing is ever equal to `NULL`, so use `IS NULL`.

---

[⬅️ Back to databases](../README.md)
