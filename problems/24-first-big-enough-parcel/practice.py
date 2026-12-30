# 24 · First Big Enough Parcel
# Write your answer inside solve(), then run this file.


def solve(areas: list[int], needed: int) -> int:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve([100, 250, 250, 400], 200)
print("✅" if result == 1 else "❌", 'solve([100, 250, 250, 400], 200)', "->", result, "| expected 1")

result = solve([100, 250], 300)
print("✅" if result == -1 else "❌", 'solve([100, 250], 300)', "->", result, "| expected -1")

result = solve([], 50)
print("✅" if result == -1 else "❌", 'solve([], 50)', "->", result, "| expected -1")

result = solve([80, 90, 120], 80)
print("✅" if result == 0 else "❌", 'solve([80, 90, 120], 80)', "->", result, "| expected 0")
