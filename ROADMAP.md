# Roadmap: 24 Weeks, 7 Phases

Each phase ends with an **exit test**. Do not move on until you pass it.
Problem numbers refer to [PROBLEMS.md](PROBLEMS.md).

---

## Phase 0: Foundations (Weeks 1-2)

Goal: write loops and conditions without thinking about syntax; reason about cost.

- Week 1: loops, conditions, lists, strings, dictionaries. Do [week01/](week01/).
- Week 2: Big-O (how running time grows with input size).
  - O(1) constant, O(log n) halving, O(n) one pass, O(n log n) sorting, O(n^2) nested loops, O(2^n) all subsets.
  - Count the loops; nested loops multiply, loops one after another add.
  - Space cost: extra memory used besides the input.
  - Solve the "Phase 0" list in PROBLEMS.md.
- Logic training: 1 puzzle a day from THINKING.md section "Logic puzzles".

Exit test:
- Write FizzBuzz, reverse a string, count characters with a dict, each in under 3 minutes.
- Give Big-O of 10 random code snippets correctly (week01 Day 7 quiz).

---

## Phase 1: Arrays, Strings, Hashing (Weeks 3-6)

- Week 3: Hash maps and sets (lookup in O(1) on average).
- Week 4: Two pointers (two indexes moving toward each other or in the same direction).
- Week 5: Sliding window (a range that grows on the right and shrinks on the left).
- Week 6: Prefix sums (running totals so any range sum is one subtraction) and intervals.

Exit test: solve 3 unseen Easy problems in 45 minutes total, and 1 Medium in 30 minutes.

---

## Phase 2: Recursion, Sorting, Binary Search (Weeks 7-9)

- Week 7: Recursion (a function that calls itself on a smaller input). Base case, then recursive case. Draw the call tree.
- Week 8: Sorting. Code merge sort and quick sort yourself once. Learn when sorting first makes a problem easy.
- Week 9: Binary search (cut the search space in half each step), including "binary search on the answer".

Exit test: code merge sort and binary search from memory with no bugs, first try.

---

## Phase 3: Linked Lists, Stacks, Queues, Heaps (Weeks 10-12)

- Week 10: Linked lists. Dummy head node, fast/slow pointers, reversal.
- Week 11: Stacks and queues. Monotonic stack (a stack kept in sorted order, for "next greater element" problems).
- Week 12: Heaps (priority queues: always give the smallest item fast). Top-K problems.

Exit test: reverse a linked list iteratively and recursively; solve one monotonic stack Medium unseen.

---

## Phase 4: Trees and Graphs (Weeks 13-16)

- Week 13: Binary trees. DFS (depth-first: go deep first) traversals, height, path problems.
- Week 14: BST (binary search tree: left < node < right), BFS (breadth-first: level by level), tries (prefix trees for words).
- Week 15: Graphs. Adjacency lists, BFS/DFS on grids, cycle detection, topological sort (order tasks so each comes after what it depends on).
- Week 16: Union-Find (fast "are these in the same group?"), Dijkstra (shortest path with weights), minimum spanning tree.

Exit test: solve "Number of Islands" and "Course Schedule" unseen-style in 20 minutes each.

---

## Phase 5: Backtracking, Greedy, Dynamic Programming (Weeks 17-21)

- Week 17: Backtracking (try a choice, recurse, undo the choice). Subsets, permutations, combinations.
- Week 18: Greedy (take the best local choice; must prove it never hurts). Intervals, jump games.
- Week 19: DP 1D (dynamic programming: save answers to subproblems so each is solved once).
- Week 20: DP 2D (grids, two strings).
- Week 21: DP on knapsack, intervals, and states.

DP method, every time:
1. Define state in words: `dp[i]` = "best answer for the first i items".
2. Write the transition: how `dp[i]` comes from smaller states.
3. Base cases.
4. Order of filling.
5. Start with recursion + memo (cache), then convert to a table.

Exit test: solve Coin Change, LCS, and Word Break from a blank page, each under 25 minutes.

---

## Phase 6: Advanced and Expert (Weeks 22-24, then ongoing)

- Bit manipulation (using binary digits directly: XOR, masks).
- Fenwick tree / segment tree (fast range sums with updates).
- String algorithms: KMP (fast substring search), rolling hash.
- Advanced graphs: 0-1 BFS, strongly connected components, bridges.
- Weekly contests on LeetCode or Codeforces. Upsolve (solve after the contest) every problem you missed.
- Mock interviews: solve aloud, 45 minutes, a friend or a timer.

Expert markers:
- You name the pattern within 5 minutes for most Mediums.
- You can prove why your approach is correct, not only that it passed.
- You solve 3 of 4 problems in a LeetCode weekly contest.
- Codeforces rating 1600+ (optional, for competitive depth).

---

## Weekly rhythm

- Mon to Fri: new topic + problems.
- Sat: mixed review. Pick 3 random solved problems, solve with no notes, timed.
- Sun: rest, or a contest.
