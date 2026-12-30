# 21 · Next Taller Building
# Write your answer inside solve(), then run this file.


def solve(heights: list[int]) -> list[int]:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([4, 2, 6, 5])
print("✅" if result == [6, 6, -1, -1] else "❌", 'solve([4, 2, 6, 5])', "->", result, "| expected [6, 6, -1, -1]")

result = solve([1, 2, 3])
print("✅" if result == [2, 3, -1] else "❌", 'solve([1, 2, 3])', "->", result, "| expected [2, 3, -1]")

result = solve([3, 3])
print("✅" if result == [-1, -1] else "❌", 'solve([3, 3])', "->", result, "| expected [-1, -1]")

result = solve([5, 1, 2, 7])
print("✅" if result == [7, 2, 7, -1] else "❌", 'solve([5, 1, 2, 7])', "->", result, "| expected [7, 2, 7, -1]")
