# 12 · Count Hilltops
# Write your answer inside solve(), then run this file.


def solve(heights: list[int]) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([1, 5, 2, 6, 3])
print("✅" if result == 2 else "❌", 'solve([1, 5, 2, 6, 3])', "->", result, "| expected 2")

result = solve([1, 4, 4, 2])
print("✅" if result == 0 else "❌", 'solve([1, 4, 4, 2])', "->", result, "| expected 0")

result = solve([1, 2, 3])
print("✅" if result == 0 else "❌", 'solve([1, 2, 3])', "->", result, "| expected 0")

result = solve([7])
print("✅" if result == 0 else "❌", 'solve([7])', "->", result, "| expected 0")
