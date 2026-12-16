# Core Patterns with Templates

Learn the idea, then the template. Re-type each template from memory once a week until it is automatic.

---

## 1. Hash map lookup

Idea: store what you have seen so the next lookup is O(1).

```python
def two_sum(nums, target):
    seen = {}                      # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []
```
Time O(n), space O(n).

---

## 2. Two pointers (opposite ends)

Idea: on sorted data, move the pointer that can improve the answer.

```python
def pair_sum_sorted(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        s = nums[lo] + nums[hi]
        if s == target:
            return [lo, hi]
        if s < target:
            lo += 1                # need bigger
        else:
            hi -= 1                # need smaller
    return []
```

## 2b. Two pointers (same direction: read / write)

```python
def remove_duplicates(nums):       # nums is sorted
    write = 0
    for read in range(len(nums)):
        if read == 0 or nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write
```

---

## 3. Sliding window (variable size)

Idea: grow right; while the window breaks the rule, shrink left.

```python
def longest_unique_substring(s):
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1    # shrink past the repeat
        last[ch] = right
        best = max(best, right - left + 1)
    return best
```

---

## 4. Prefix sums

Idea: `pre[i]` = sum of first i items, so `sum(a[l..r]) = pre[r+1] - pre[l]`.

```python
def subarray_sum_equals_k(nums, k):
    count, running = 0, 0
    seen = {0: 1}                  # prefix sum -> how many times
    for x in nums:
        running += x
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count
```

---

## 5. Binary search

Idea: keep a range where the answer must be; halve it.

```python
def first_true(lo, hi, ok):        # smallest x in [lo, hi] with ok(x) True
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid               # mid may be the answer
        else:
            lo = mid + 1
    return lo
```
Use for "binary search on the answer": `ok(speed)` = "can finish in time at this speed".

---

## 6. Fast / slow pointers (linked list)

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False
```

## 6b. Reverse a linked list

```python
def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev
```

---

## 7. Monotonic stack

Idea: keep a stack of indexes whose values decrease; when a bigger value comes, it is the "next greater" for everything it pops.

```python
def next_greater(nums):
    ans = [-1] * len(nums)
    stack = []                     # indexes, values decreasing
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        stack.append(i)
    return ans
```

---

## 8. Heap (top K)

```python
import heapq
def top_k_largest(nums, k):
    heap = []                      # min-heap of size k
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)    # drop the smallest
    return sorted(heap, reverse=True)
```
Time O(n log k).

---

## 9. Tree DFS (recursive)

```python
def max_depth(root):
    if not root:
        return 0                   # base case
    return 1 + max(max_depth(root.left), max_depth(root.right))
```
Ask: "What does each child need to return so the parent can answer?"

## 9b. BFS (level order / shortest steps)

```python
from collections import deque
def bfs(start, neighbors):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nxt in neighbors(node):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                q.append(nxt)
    return dist
```

---

## 10. Grid DFS (islands)

```python
def count_islands(grid):
    rows, cols = len(grid), len(grid[0])
    def sink(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        sink(r + 1, c); sink(r - 1, c); sink(r, c + 1); sink(r, c - 1)
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count
```

---

## 11. Topological sort (Kahn's algorithm)

```python
from collections import deque
def topo_order(n, edges):          # edges: (before, after)
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in edges:
        graph[a].append(b)
        indeg[b] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []   # [] means a cycle
```

---

## 12. Union-Find

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[ra] = rb
        return True
```

---

## 13. Dijkstra

```python
import heapq
def dijkstra(graph, src):          # graph[u] = [(v, weight), ...]
    dist = {src: 0}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue               # stale entry
        for v, w in graph[u]:
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist
```

---

## 14. Backtracking

```python
def subsets(nums):
    res, path = [], []
    def go(i):
        if i == len(nums):
            res.append(path[:])
            return
        path.append(nums[i]); go(i + 1); path.pop()   # take it
        go(i + 1)                                      # skip it
    go(0)
    return res
```
Shape: choose, explore, un-choose.

---

## 15. Dynamic programming

Top-down (recursion + cache):
```python
from functools import cache
def climb_stairs(n):
    @cache
    def ways(i):
        if i <= 1:
            return 1
        return ways(i - 1) + ways(i - 2)
    return ways(n)
```

Bottom-up (table):
```python
def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount      # dp[a] = fewest coins to make a
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != INF else -1
```

---

## 16. Intervals (greedy after sort)

```python
def merge_intervals(intervals):
    intervals.sort()
    out = []
    for start, end in intervals:
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out
```
