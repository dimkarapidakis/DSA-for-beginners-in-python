# 13 · Evens First
# Write your answer inside solve(), then run this file.


def solve(nums: list[int]) -> list[int]:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([3, 8, 5, 2, 6])
print("✅" if result == [8, 2, 6, 3, 5] else "❌", 'solve([3, 8, 5, 2, 6])', "->", result, "| expected [8, 2, 6, 3, 5]")

result = solve([1, 3])
print("✅" if result == [1, 3] else "❌", 'solve([1, 3])', "->", result, "| expected [1, 3]")

result = solve([])
print("✅" if result == [] else "❌", 'solve([])', "->", result, "| expected []")

result = solve([-3, -2, 0])
print("✅" if result == [-2, 0, -3] else "❌", 'solve([-3, -2, 0])', "->", result, "| expected [-2, 0, -3]")
