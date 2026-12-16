"""Day 5: Math and logic."""


def gcd(a, b):
    """Greatest common divisor of two non-negative ints (not both 0).
    gcd(12, 18) -> 6
    Use Euclid's rule: gcd(a, b) = gcd(b, a % b), and gcd(a, 0) = a.
    Think: why is this rule true? Any number dividing a and b also divides a % b.
    """
    pass


def fizzbuzz(n):
    """Return a list of strings for 1..n:
    "FizzBuzz" if divisible by 3 and 5, "Fizz" if by 3, "Buzz" if by 5, else the number.
    fizzbuzz(5) -> ["1", "2", "Fizz", "4", "Buzz"]
    Think: why must the "both" check come first?
    """
    pass


def digital_root(n):
    """Add the digits of n (n >= 0) repeatedly until one digit is left.
    digital_root(38) -> 3 + 8 = 11 -> 1 + 1 = 2
    Bonus: find an O(1) formula. Try n = 1..20 and look for a pattern.
    """
    pass
