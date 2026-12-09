
def prime_number():
    primes = []

    for n in range(1, 101):
        c = 0

        for i in range(1, n + 1):
            if n % i == 0:
                c = c + 1

        if c == 2:
            primes.append(n)

    return primes

print(prime_number())
