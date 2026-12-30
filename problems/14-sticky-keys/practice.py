# 14 · Sticky Keys
# Write your answer inside solve(), then run this file.


def solve(s: str) -> str:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve("ppythoonnn")
print("✅" if result == 'python' else "❌", 'solve("ppythoonnn")', "->", result, "| expected 'python'")

result = solve("abab")
print("✅" if result == 'abab' else "❌", 'solve("abab")', "->", result, "| expected 'abab'")

result = solve("")
print("✅" if result == '' else "❌", 'solve("")', "->", result, "| expected ''")

result = solve("zzzz")
print("✅" if result == 'z' else "❌", 'solve("zzzz")', "->", result, "| expected 'z'")
