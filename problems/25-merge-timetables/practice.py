# 25 · Merge Timetables
# Write your answer inside solve(), then run this file.


def solve(bus: list[int], tram: list[int]) -> list[int]:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([10, 30, 50], [20, 30, 60])
print("✅" if result == [10, 20, 30, 50, 60] else "❌", 'solve([10, 30, 50], [20, 30, 60])', "->", result, "| expected [10, 20, 30, 50, 60]")

result = solve([], [5])
print("✅" if result == [5] else "❌", 'solve([], [5])', "->", result, "| expected [5]")

result = solve([1, 2], [1, 2])
print("✅" if result == [1, 2] else "❌", 'solve([1, 2], [1, 2])', "->", result, "| expected [1, 2]")

result = solve([7, 8], [1])
print("✅" if result == [1, 7, 8] else "❌", 'solve([7, 8], [1])', "->", result, "| expected [1, 7, 8]")
