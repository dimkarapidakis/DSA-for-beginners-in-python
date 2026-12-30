# 15 · Missing House Number
# Write your answer inside solve(), then run this file.


def solve(houses: list[int]) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([2, 8, 4])
print("✅" if result == 6 else "❌", 'solve([2, 8, 4])', "->", result, "| expected 6")

result = solve([2, 4])
print("✅" if result == 6 else "❌", 'solve([2, 4])', "->", result, "| expected 6")

result = solve([4])
print("✅" if result == 2 else "❌", 'solve([4])', "->", result, "| expected 2")

result = solve([10, 2, 6, 8])
print("✅" if result == 4 else "❌", 'solve([10, 2, 6, 8])', "->", result, "| expected 4")
