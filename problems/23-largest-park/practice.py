# 23 · Largest Park
# Write your answer inside solve(), then run this file.


def solve(grid: list[list[int]]) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([[1, 1, 0], [0, 1, 0], [1, 0, 0]])
print("✅" if result == 3 else "❌", 'solve([[1, 1, 0], [0, 1, 0], [1, 0, 0]])', "->", result, "| expected 3")

result = solve([[0, 0]])
print("✅" if result == 0 else "❌", 'solve([[0, 0]])', "->", result, "| expected 0")

result = solve([[1]])
print("✅" if result == 1 else "❌", 'solve([[1]])', "->", result, "| expected 1")

result = solve([[1, 0, 1], [1, 0, 1], [0, 0, 1]])
print("✅" if result == 3 else "❌", 'solve([[1, 0, 1], [1, 0, 1], [0, 0, 1]])', "->", result, "| expected 3")
