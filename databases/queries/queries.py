# Basic SQL queries with SQLite

import sqlite3

db = sqlite3.connect(":memory:")

db.execute("CREATE TABLE cities (id INTEGER PRIMARY KEY, name TEXT, region TEXT, population INTEGER)")
db.executemany("INSERT INTO cities (name, region, population) VALUES (?, ?, ?)", [
    ("Riverton", "North", 320000),
    ("Hillford", "North", 90000),
    ("Lakeside", "North", 150000),
    ("Porto Blu", "South", 210000),
    ("Sandbay", "South", 40000),
])

print("Cities above 100000, biggest first:")
for row in db.execute("SELECT name, population FROM cities WHERE population > 100000 ORDER BY population DESC"):
    print(" ", row)

print("Cities and total population per region:")
for row in db.execute("SELECT region, COUNT(*), SUM(population) FROM cities GROUP BY region ORDER BY region"):
    print(" ", row)

print("Regions with more than 2 cities:")
for row in db.execute("SELECT region, COUNT(*) FROM cities GROUP BY region HAVING COUNT(*) > 2"):
    print(" ", row)

print("Search with a safe parameter:")
name = "Sandbay"
for row in db.execute("SELECT name, region FROM cities WHERE name = ?", (name,)):
    print(" ", row)

db.close()
