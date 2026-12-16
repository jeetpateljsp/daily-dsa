"""Day 6 solutions."""


def merge_sorted(a, b):
    # Always take the smaller front item. O(len(a) + len(b)).
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out


def remove_duplicates_sorted(nums):
    # Invariant: nums[:write] holds the unique values seen so far, in order.
    write = 0
    for read in range(len(nums)):
        if read == 0 or nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write


def is_subsequence(s, t):
    # Greedy: match each char of s at the earliest spot in t. O(len(t)).
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)
