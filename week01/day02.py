"""Day 2: Lists (arrays).

No max(), sorted(), .sort() or reversed(). Loops only.
Each function shows the method as comments: restate -> examples -> plan -> code -> trace -> cost.
Read top to bottom, then close this file and re-type it from memory.

New idea today: the INVARIANT, a fact that is true at every step of the loop.
If you can state the invariant, you can trust the loop.
"""


def find_max(nums):
    """Return the largest value. Return None for an empty list."""
    # 1. Restate: walk the list once, remember the biggest value seen.
    # 2. Examples:
    #    [3, -1, 7, 2] -> 7    (normal)
    #    [-5, -2]      -> -2   (edge: all negative)
    #    []            -> None (edge: nothing to compare)
    # 3. Plan:
    #    - Empty list -> return None.
    #    - Start best at nums[0], NOT at 0. (Starting at 0 gives 0 for [-5, -2]: wrong.)
    #    - For every other value, if it is bigger, replace best.
    # Invariant: after looking at nums[0..i], best = largest of nums[0..i].
    if not nums:
        return None
    best = nums[0]
    for x in nums[1:]:
        if x > best:
            best = x
    return best
    # 4. Trace [3, -1, 7, 2]: best=3 -> -1 no -> 7 yes, best=7 -> 2 no. Returns 7.
    # 5. Cost: O(n) time (each value checked once), O(1) extra space.
    #    Note: nums[1:] makes a copy (O(n) space). To avoid it:
    #    for i in range(1, len(nums)): x = nums[i]


def reverse_in_place(nums):
    """Reverse the list in place (no new list) and return it."""
    # 1. Restate: change the SAME list so its order is backward. No second list.
    # 2. Examples:
    #    [1, 2, 3]    -> [3, 2, 1]     (odd length: middle stays)
    #    [1, 2, 3, 4] -> [4, 3, 2, 1]  (even length: every item moves)
    #    []           -> []            (edge)
    # 3. Plan: two pointers.
    #    - lo at the start, hi at the end.
    #    - Swap nums[lo] and nums[hi], then move both inward.
    #    - Stop when they meet or cross (lo >= hi).
    # Invariant: everything left of lo and right of hi is already in its final place.
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]   # Python swap, no temp variable needed
        lo += 1
        hi -= 1
    return nums
    # 4. Trace [1, 2, 3, 4]:
    #    lo=0, hi=3: swap -> [4, 2, 3, 1]
    #    lo=1, hi=2: swap -> [4, 3, 2, 1]
    #    lo=2, hi=1: stop.
    #    Trace []: hi = -1, 0 < -1 is False, the loop never runs. Safe.
    # 5. Cost: n/2 swaps -> O(n) time, O(1) extra space.
    # Why `lo < hi` and not `lo <= hi`: when lo == hi it is the middle item; swapping it
    # with itself is harmless but pointless. `lo < hi` is the cleaner stop.


def second_largest(nums):
    """Return the second largest DISTINCT value, or None if it does not exist."""
    # 1. Restate: the biggest value that is strictly smaller than the maximum.
    # 2. Examples:
    #    [5, 1, 5, 3]  -> 3     (duplicate max must not count twice)
    #    [4, 4]        -> None  (only one distinct value)
    #    [1]           -> None
    #    [-1, -2, -3]  -> -2    (negatives: do not start at 0)
    #    [1, 2]        -> 1     (max comes after: second must be updated when first changes)
    # 3. Brute force: find max, remove all copies, find max again. Two passes. Fine, but
    #    goal is one pass.
    # 4. Plan (one pass): keep two slots, first and second, both None at the start.
    #    For each x:
    #    - x > first: x is the new best, and the old best drops down to second.
    #    - x == first: duplicate of the best -> ignore.
    #    - first > x > second: x is the new second.
    # Invariant: after each step, first and second are the top two DISTINCT values seen so far.
    first = second = None
    for x in nums:
        if first is None or x > first:
            first, second = x, first          # old first becomes second
        elif x != first and (second is None or x > second):
            second = x
    return second
    # 5. Trace [5, 1, 5, 3]:
    #    x=5: first=5, second=None
    #    x=1: not > 5; 1 != 5 and second is None -> second=1
    #    x=5: not > 5; 5 == first -> ignore
    #    x=3: not > 5; 3 != 5 and 3 > 1 -> second=3
    #    Returns 3.
    #    Trace [1, 2]: x=1: first=1 -> x=2: 2 > 1 -> first=2, second=1. Returns 1.
    #    Bug to avoid: writing `first = x` without moving the old first down. Then [1, 2] returns None.
    # 6. Cost: O(n) time, O(1) extra space.
    # Why None and not 0 or -infinity as the start: None means "nothing seen yet", which is
    # exactly the answer to return when no second value exists.
