"""Day 2 solutions."""


def find_max(nums):
    # O(n) time, O(1) space.
    if not nums:
        return None
    best = nums[0]
    for x in nums[1:]:
        if x > best:
            best = x
    return best


def reverse_in_place(nums):
    # Two pointers meet in the middle. n/2 swaps -> O(n) time, O(1) space.
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]
        lo += 1
        hi -= 1
    return nums


def second_largest(nums):
    # Keep the top two distinct values seen so far. One pass, O(1) space.
    first = second = None
    for x in nums:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    return second
