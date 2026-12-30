# 20 · Undo Button
# Write your answer inside solve(), then run this file.


def solve(s: str) -> str:
    # your code here
    pass


# ---- tests (no need to change anything below) ----

result = solve("cax<t")
print("✅" if result == 'cat' else "❌", 'solve("cax<t")', "->", result, "| expected 'cat'")

result = solve("a<<b")
print("✅" if result == 'b' else "❌", 'solve("a<<b")', "->", result, "| expected 'b'")

result = solve("ab<<")
print("✅" if result == '' else "❌", 'solve("ab<<")', "->", result, "| expected ''")

result = solve("<")
print("✅" if result == '' else "❌", 'solve("<")', "->", result, "| expected ''")
