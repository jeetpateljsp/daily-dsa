"""Day 1 solutions. Read only after a real attempt."""


def sum_to_n(n):
    # Loop: O(n) time. Formula n*(n+1)/2 is O(1):
    # pair 1 with n, 2 with n-1, ... each pair sums to n+1, and there are n/2 pairs.
    if n <= 0:
        return 0
    return n * (n + 1) // 2


def count_digits(n):
    # O(number of digits) = O(log10 n).
    n = abs(n)
    count = 1
    while n >= 10:
        n //= 10
        count += 1
    return count


def is_prime(n):
    # If n = a * b with a <= b, then a <= sqrt(n). So testing up to sqrt(n) finds any factor.
    # O(sqrt n).
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
