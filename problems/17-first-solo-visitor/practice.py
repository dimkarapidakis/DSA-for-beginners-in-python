# 17 · First Solo Visitor
# Write your answer inside solve(), then run this file.


def solve(visitors: list[int]) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([7, 3, 7, 5, 3, 9])
print("✅" if result == 5 else "❌", 'solve([7, 3, 7, 5, 3, 9])', "->", result, "| expected 5")

result = solve([2, 2])
print("✅" if result == -1 else "❌", 'solve([2, 2])', "->", result, "| expected -1")

result = solve([])
print("✅" if result == -1 else "❌", 'solve([])', "->", result, "| expected -1")

result = solve([4])
print("✅" if result == 4 else "❌", 'solve([4])', "->", result, "| expected 4")
