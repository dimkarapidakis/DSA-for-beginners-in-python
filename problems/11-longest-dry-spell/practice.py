# 11 · Longest Dry Spell
# Write your answer inside solve(), then run this file.


def solve(rain: list[int]) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([0, 0, 5, 0, 0, 0, 2])
print("✅" if result == 3 else "❌", 'solve([0, 0, 5, 0, 0, 0, 2])', "->", result, "| expected 3")

result = solve([4, 1, 7])
print("✅" if result == 0 else "❌", 'solve([4, 1, 7])', "->", result, "| expected 0")

result = solve([])
print("✅" if result == 0 else "❌", 'solve([])', "->", result, "| expected 0")

result = solve([3, 0, 0])
print("✅" if result == 2 else "❌", 'solve([3, 0, 0])', "->", result, "| expected 2")
