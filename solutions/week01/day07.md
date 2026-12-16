# Day 7 quiz answers

1. O(n): one loop.
2. O(n^2): nested loops multiply.
3. O(n^2): about n^2 / 2 steps; constants are dropped.
4. O(log n): i doubles, so it reaches n after log2(n) steps.
5. O(n): loops one after another add: n + n = 2n -> O(n).
6. O(n log n): n outer steps, each with a log n inner loop.
7. `x in list` is O(n) (checks each item). `x in set` is O(1) on average (hash lookup).
8. O(2^n): each call makes 2 calls; the call tree doubles each level.
9. O(1): fixed 100 steps, no matter how big n is.
10. O(n log n): sort is O(n log n), the loop O(n); the bigger term wins.
11. O(n^2) in theory: each `s + ch` copies the whole string. Fix: collect pieces in a list, then `"".join(pieces)` for O(n). (CPython sometimes optimizes this, but do not rely on it.)
12. O(n log n): each level of the call tree does n total work, and there are log n levels. Same shape as merge sort.
