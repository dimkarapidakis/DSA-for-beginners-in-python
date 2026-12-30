# Fast power (exponent must be 0 or a positive integer)


def fast_power(base, exponent):
    result = 1
    while exponent > 0:
        print("exponent", exponent, "| base", base, "| result", result)
        if exponent % 2 == 1:
            result = result * base
        base = base * base
        exponent = exponent // 2
    return result


# ---- example ----

if __name__ == "__main__":
    print("3 to the 13th:", fast_power(3, 13))
