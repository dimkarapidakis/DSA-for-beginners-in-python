# Joins with SQLite

import sqlite3

db = sqlite3.connect(":memory:")

db.execute("CREATE TABLE cities (id INTEGER PRIMARY KEY, name TEXT)")
db.execute("CREATE TABLE stations (id INTEGER PRIMARY KEY, name TEXT, city_id INTEGER REFERENCES cities(id))")

db.executemany("INSERT INTO cities (id, name) VALUES (?, ?)", [
    (1, "Riverton"),
    (2, "Hillford"),
    (3, "Lakeside"),
])
db.executemany("INSERT INTO stations (name, city_id) VALUES (?, ?)", [
    ("Center", 1),
    ("Airport", 1),
    ("Market", 2),
])

print("INNER JOIN:")
for row in db.execute("""
    SELECT cities.name, stations.name
    FROM cities
    JOIN stations ON stations.city_id = cities.id
    ORDER BY cities.id, stations.id
"""):
    print(" ", row)

print("LEFT JOIN:")
for row in db.execute("""
    SELECT cities.name, stations.name
    FROM cities
    LEFT JOIN stations ON stations.city_id = cities.id
    ORDER BY cities.id, stations.id
"""):
    print(" ", row)

print("Stations per city:")
for row in db.execute("""
    SELECT cities.name, COUNT(stations.id)
    FROM cities
    LEFT JOIN stations ON stations.city_id = cities.id
    GROUP BY cities.id
    ORDER BY cities.id
"""):
    print(" ", row)

db.close()
