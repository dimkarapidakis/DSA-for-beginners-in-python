# 22 · Ticket Line
# Write your answer inside solve(), then run this file.


def solve(tickets: list[int]) -> list[int]:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([2, 1, 3])
print("✅" if result == [1, 0, 2] else "❌", 'solve([2, 1, 3])', "->", result, "| expected [1, 0, 2]")

result = solve([1, 1])
print("✅" if result == [0, 1] else "❌", 'solve([1, 1])', "->", result, "| expected [0, 1]")

result = solve([5])
print("✅" if result == [0] else "❌", 'solve([5])', "->", result, "| expected [0]")

result = solve([3, 2, 1])
print("✅" if result == [2, 1, 0] else "❌", 'solve([3, 2, 1])', "->", result, "| expected [2, 1, 0]")
