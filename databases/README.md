# 🗄️ Databases

Your variables disappear when the program ends. A **database** keeps data safe on disk, lets many programs use it, and answers questions about it quickly.

## The relational model

Data lives in **tables**. A row is one record and a column is one property.

```text
cities                              stations
id | name         | population      id | name    | city_id
---+--------------+-----------      ---+---------+--------
1  | Athens       | 643000          1  | Center  | 1
2  | Thessaloniki | 319000          2  | Port    | 2
```

- **Primary key:** a column that identifies each row, here `id`. It is never repeated.
- **Foreign key:** a column that points to the primary key of another table, here `city_id`.

You talk to it in **SQL**. You describe *what* you want, and the database decides *how* to find it.

## Inside

| Topic | You learn |
|---|---|
| [Queries](queries) | `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY` |
| [Joins](joins) | Combining two tables |
| [Indexes](indexes) | Why some queries are fast and others slow |

## What does this have to do with data structures?

Everything here is built on the other folders. An index is a [tree](../data-structures/hierarchical/tree) that lets the database do a kind of [binary search](../algorithms/binary-search), and a common way to join two tables is with a [hash map](../data-structures/hash-based/hash-map).

## Setup

None. All the examples use **SQLite** through `sqlite3`, which comes with Python. The data is small, partly made up, and lives only in memory (`":memory:"`), so you can't break anything.

---

[⬅️ Back to the main page](../README.md)
