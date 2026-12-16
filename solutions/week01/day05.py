"""Day 5 solutions."""


def gcd(a, b):
    # Each two steps at least halve the larger number -> O(log min(a, b)).
    while b:
        a, b = b, a % b
    return a


def fizzbuzz(n):
    # 15 must be checked first, or "Fizz" would match 15 before "FizzBuzz".
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out


def digital_root(n):
    # Pattern for n = 1..20: 1..9, 1..9, 1, 2 -> repeats every 9.
    # Reason: 10 = 9 + 1, so a number and its digit sum leave the same remainder mod 9.
    if n == 0:
        return 0
    return 1 + (n - 1) % 9
