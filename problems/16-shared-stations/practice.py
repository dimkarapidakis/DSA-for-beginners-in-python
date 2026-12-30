# 16 · Shared Stations
# Write your answer inside solve(), then run this file.


def solve(line_a: list[str], line_b: list[str]) -> list[str]:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve(["Port", "Center", "Park"], ["Park", "Port", "Airport"])
print("✅" if result == ['Port', 'Park'] else "❌", 'solve(["Port", "Center", "Park"], ["Park", "Port", "Airport"])', "->", result, "| expected ['Port', 'Park']")

result = solve(["A", "B", "A"], ["A"])
print("✅" if result == ['A'] else "❌", 'solve(["A", "B", "A"], ["A"])', "->", result, "| expected ['A']")

result = solve(["A"], ["B"])
print("✅" if result == [] else "❌", 'solve(["A"], ["B"])', "->", result, "| expected []")

result = solve([], ["A"])
print("✅" if result == [] else "❌", 'solve([], ["A"])', "->", result, "| expected []")
