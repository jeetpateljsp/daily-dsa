"""Day 4: Dictionaries and sets (hash maps).

Key idea: a dict answers "have I seen this?" in O(1) on average,
which turns many O(n^2) double loops into O(n) single loops.
"""


def char_frequency(s):
    """Return a dict mapping each character to how many times it appears.
    char_frequency("aab") -> {"a": 2, "b": 1}
    """
    pass


def first_unique_index(s):
    """Return the index of the first character that appears exactly once, or -1.
    first_unique_index("leetcode") -> 0
    first_unique_index("aabb") -> -1
    Hint: two passes. First count, then find.
    """
    pass


def has_duplicate(nums):
    """Return True if any value appears at least twice.
    First write the O(n^2) double-loop version. Then the O(n) set version.
    Keep only the fast one.
    """
    pass
