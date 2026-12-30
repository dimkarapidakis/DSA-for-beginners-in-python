# What an index changes, with SQLite

import sqlite3
import time

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE people (id INTEGER PRIMARY KEY, email TEXT)")

rows = []
for i in range(100000):
    rows.append(("user" + str(i) + "@mail.com",))
db.executemany("INSERT INTO people (email) VALUES (?)", rows)

query = "SELECT id FROM people WHERE email = ?"

for step in ["without index", "with index"]:
    if step == "with index":
        db.execute("CREATE INDEX idx_email ON people(email)")

    plan = db.execute("EXPLAIN QUERY PLAN " + query, ("user70000@mail.com",)).fetchone()

    start = time.perf_counter()
    for i in range(100):
        db.execute(query, ("user70000@mail.com",)).fetchall()
    seconds = time.perf_counter() - start

    print(step)
    print("  plan:", plan[3])
    print("  100 searches:", round(seconds * 1000, 2), "ms")

db.close()
