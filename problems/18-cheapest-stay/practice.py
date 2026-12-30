# 18 · Cheapest Stay
# Write your answer inside solve(), then run this file.


def solve(prices: list[int], k: int) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([40, 10, 20, 30, 15], 2)
print("✅" if result == 30 else "❌", 'solve([40, 10, 20, 30, 15], 2)', "->", result, "| expected 30")

result = solve([5, 5, 5], 3)
print("✅" if result == 15 else "❌", 'solve([5, 5, 5], 3)', "->", result, "| expected 15")

result = solve([9, 4, 7], 1)
print("✅" if result == 4 else "❌", 'solve([9, 4, 7], 1)', "->", result, "| expected 4")

result = solve([8, 6, 1, 1], 2)
print("✅" if result == 2 else "❌", 'solve([8, 6, 1, 1], 2)', "->", result, "| expected 2")
