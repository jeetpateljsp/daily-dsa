"""Day 4 solutions."""


def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def first_unique_index(s):
    # Pass 1 counts, pass 2 finds. O(n) time, O(k) space (k = distinct chars).
    freq = char_frequency(s)
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1


def has_duplicate(nums):
    # Slow version compares every pair: O(n^2). This one is O(n) with a set.
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
