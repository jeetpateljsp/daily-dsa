"""Day 3 solutions."""


def is_palindrome(s):
    # Two pointers skip non-alphanumeric chars. O(n) time, O(1) space.
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if not s[lo].isalnum():
            lo += 1
        elif not s[hi].isalnum():
            hi -= 1
        elif s[lo].lower() != s[hi].lower():
            return False
        else:
            lo += 1
            hi -= 1
    return True


def count_vowels(s):
    vowels = set("aeiouAEIOU")   # set lookup is O(1)
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count


def reverse_words(s):
    # split() with no argument drops empty pieces from repeated spaces.
    words = s.split()
    lo, hi = 0, len(words) - 1
    while lo < hi:
        words[lo], words[hi] = words[hi], words[lo]
        lo += 1
        hi -= 1
    return " ".join(words)
