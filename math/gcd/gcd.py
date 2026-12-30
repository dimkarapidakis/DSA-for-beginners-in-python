# Greatest common divisor and least common multiple


def gcd(a, b):
    while b != 0:
        print(a, "%", b, "=", a % b)
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


# ---- example ----

if __name__ == "__main__":
    print("gcd of 48 and 18:", gcd(48, 18))
    print("lcm of 12 and 18:", lcm(12, 18))
