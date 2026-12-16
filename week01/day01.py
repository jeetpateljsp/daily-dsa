"""Day 1: Loops and conditions.

Each function shows the 7-step method from THINKING.md as comments:
restate -> examples -> plan -> code -> check -> cost.
Read the comments top to bottom, then close this file and re-type it from memory.
"""


def sum_to_n(n):
    """Return 1 + 2 + ... + n. Return 0 if n <= 0."""
    # 1. Restate: add every whole number from 1 up to n.
    # 2. Examples:
    #    n = 4  -> 1 + 2 + 3 + 4 = 10   (normal)
    #    n = 0  -> nothing to add -> 0  (edge)
    #    n = -3 -> nothing to add -> 0  (edge)
    # 3. Plan: start a running total at 0; for each i from 1 to n, add i.
    #    range(1, n + 1) is empty when n <= 0, so the edge cases need no special code.
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
    # 4. Trace n = 4: total = 0 -> 1 -> 3 -> 6 -> 10. Correct.
    # 5. Cost: the loop runs n times -> O(n) time, O(1) extra space.
    #
    # Bonus, no loop (O(1)): pair the first and last numbers.
    #    1 + 4 = 5, 2 + 3 = 5 -> n/2 pairs, each summing to n + 1.
    #    So the sum = n * (n + 1) / 2. Check: 4 * 5 / 2 = 10.


def sum_to_n_formula(n):
    """Same answer in O(1) using the pairing idea above."""
    if n <= 0:
        return 0
    return n * (n + 1) // 2      # // keeps the result an int


def count_digits(n):
    """Return how many digits n has. Treat negative numbers like positive."""
    # 1. Restate: how many characters does n need when written in base 10, ignoring the sign?
    # 2. Examples:
    #    405   -> 3     (normal)
    #    0     -> 1     (edge: zero still has one digit)
    #    -405  -> 3     (edge: the sign is not a digit)
    # 3. Plan:
    #    - Remove the sign with abs().
    #    - Start the count at 1 (every number has at least one digit; this handles 0).
    #    - While n has more than one digit (n >= 10), drop the last digit with n //= 10 and count it.
    n = abs(n)
    count = 1
    while n >= 10:
        n //= 10
        count += 1
    return count
    # 4. Trace 405: count=1, n=405 -> n=40, count=2 -> n=4, count=3 -> 4 < 10, stop. Returns 3.
    #    Trace 0: 0 < 10, the loop never runs. Returns 1.
    # 5. Cost: one step per digit. A number n has about log10(n) digits -> O(log n).
    #
    # Common wrong version: count = 0; while n > 0: ...  -> returns 0 for n = 0.
    # Lesson: always test 0 before trusting a "while n > 0" loop.


def is_prime(n):
    """Return True if n is prime (only divisible by 1 and itself)."""
    # 1. Restate: n is prime if n >= 2 and no number from 2 to n-1 divides it.
    # 2. Examples:
    #    2 -> True (smallest prime), 9 -> False (3 * 3), 97 -> True
    #    0, 1, -7 -> False (primes start at 2)
    # 3. Brute force: try every i from 2 to n-1. That is O(n): too slow for big n.
    # 4. Find the waste: divisors come in pairs. If n = a * b and a <= b,
    #    then a * a <= a * b = n, so a <= sqrt(n).
    #    Example 36: pairs (2,18) (3,12) (4,9) (6,6). Every pair has one side <= 6.
    #    So if nothing up to sqrt(n) divides n, nothing above it can either.
    # 5. Plan: reject n < 2; try i = 2, 3, 4, ... while i * i <= n.
    #    i * i <= n avoids floating-point sqrt and its rounding errors.
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False      # found a divisor -> not prime
        i += 1
    return True
    # 6. Trace 9: i=2, 4<=9, 9%2=1 -> i=3, 9<=9, 9%3=0 -> False. Correct.
    #    Trace 7: i=2, 4<=7, 7%2=1 -> i=3, 9>7, stop -> True. Correct.
    # 7. Cost: at most sqrt(n) steps -> O(sqrt n). For n = 1,000,003 that is about 1,000 steps, not a million.
