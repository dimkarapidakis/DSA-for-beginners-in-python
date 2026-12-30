# Prime numbers


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


# Sieve of Eratosthenes: all primes up to n
def primes_up_to(n):
    prime = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return result


# ---- example ----

if __name__ == "__main__":
    print("49 is prime:", is_prime(49))
    print("1000003 is prime:", is_prime(1000003))
    print("primes up to 30:", primes_up_to(30))
