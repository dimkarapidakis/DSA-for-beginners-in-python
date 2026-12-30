# 🧩 Joins

Good tables don't repeat information. The name of a city is stored once, in `cities`, and every station just keeps its `city_id`. A **join** puts the two together again when you need them.

```text
cities                 stations
id | name              name    | city_id
---+----------         --------+--------
1  | Riverton          Center  | 1
2  | Hillford          Airport | 1
3  | Lakeside          Market  | 2
```

## INNER JOIN: only the matches

```sql
SELECT cities.name, stations.name
FROM cities
JOIN stations ON stations.city_id = cities.id;
```

Lakeside has no station, so it **disappears** from the result.

## LEFT JOIN: keep everything from the left table

Lakeside stays, with `NULL` in place of the station. In Python you see it as `None`. Use it when "nothing" is also an answer, for example *how many stations does each city have, including zero?*

## How does the database do it?

- **Nested loops:** for each city, look at each station. O(n · m).
- **Hash join:** put one table in a hash map by key, then read the other once. O(n + m) on average. It is the same jump as from [problem 09](../../problems/09-pair-exists) to [problem 10](../../problems/10-find-pair-indices).
- **With an index:** for each city, find its stations quickly in a [tree](../../data-structures/hierarchical/tree). SQLite works this way.

## Code

See [`joins.py`](joins.py) and run it:

```bash
python databases/joins/joins.py
```
```text
INNER JOIN:
  ('Riverton', 'Center')
  ('Riverton', 'Airport')
  ('Hillford', 'Market')
LEFT JOIN:
  ('Riverton', 'Center')
  ('Riverton', 'Airport')
  ('Hillford', 'Market')
  ('Lakeside', None)
Stations per city:
  ('Riverton', 2)
  ('Hillford', 1)
  ('Lakeside', 0)
```

## ⚠️ Common mistakes

- Forgetting the `ON` condition. You get every city with every station (3 · 3 = 9 rows here).
- Using `COUNT(*)` with a `LEFT JOIN`. It counts the `NULL` row as 1. `COUNT(stations.id)` ignores it and gives the correct 0.

---

[⬅️ Back to databases](../README.md)
