# Logical Thinking: How to Solve Any Problem

Use these 7 steps on every problem. Write each step as a comment before coding.

## The 7 steps

1. **Restate.** Say the problem in your own words. What goes in, what comes out?
2. **Examples.** Make 3 examples by hand:
   - a normal case,
   - an edge case (empty input, one item, all same, negative numbers),
   - a big case (think about limits).
3. **Brute force.** What is the simplest correct way, even if slow? State its Big-O.
4. **Find the waste.** Where does brute force repeat work? Ask:
   - Am I searching for something again and again? Use a hash map.
   - Is the input sorted, or can I sort it? Use two pointers or binary search.
   - Am I recomputing a range? Use a sliding window or prefix sums.
   - Am I solving the same subproblem twice? Use DP.
   - Do I need "the smallest/largest so far" fast? Use a heap or a monotonic stack.
5. **Plan.** Write the steps in plain words. Trace the plan on example 1 by hand.
6. **Code.** Translate the plan line by line. Clear names, no clever tricks.
7. **Check.** Trace the code on the edge cases. Then run. Then state time and space cost.

## Clues from the constraints

The input size tells you the allowed speed (about 10^8 simple steps per second):

| n up to | Allowed cost | Likely approach |
|---------|--------------|-----------------|
| 10 | O(n!) | try all orders |
| 20 | O(2^n) | try all subsets, backtracking |
| 500 | O(n^3) | triple loops, interval DP |
| 5,000 | O(n^2) | double loops, 2D DP |
| 10^5 to 10^6 | O(n log n) or O(n) | sort, heap, binary search, hash map, two pointers |
| 10^9+ | O(log n) or O(1) | binary search, math |

## Clues from the wording

| Words in the problem | Think of |
|----------------------|----------|
| "sorted array", "find position" | binary search, two pointers |
| "subarray", "substring", "contiguous" | sliding window, prefix sums |
| "pair that sums to" | hash map, or two pointers if sorted |
| "top k", "k-th largest" | heap |
| "next greater", "previous smaller" | monotonic stack |
| "all combinations / permutations" | backtracking |
| "number of ways", "min cost", "max profit" | dynamic programming |
| "shortest path", "fewest steps" | BFS (no weights), Dijkstra (weights) |
| "dependencies", "order of tasks" | topological sort |
| "connected", "groups", "same set" | union-find or DFS |
| "prefix of words" | trie |
| "intervals", "meetings" | sort by start or end, then greedy |
| "minimize the maximum", "maximize the minimum" | binary search on the answer |

## When stuck (in this order)

1. Solve a smaller version: n = 1, 2, 3. Look for a pattern.
2. Draw it. Arrays as boxes, trees as circles, states as a table.
3. Solve it by hand on paper. Watch what your brain does, then write that as code.
4. Reverse it: work backward from the answer.
5. Add a constraint: "what if the array were sorted?" Then remove it.
6. Ask: what does one step change? That is often the key idea.
7. Read one hint. Not the solution.

## Proving your idea (expert habit)

- **Invariant**: a fact that stays true at every loop step (example: "everything left of `i` is already sorted"). If you can state it, you can trust the loop.
- **Counterexample hunt**: before coding a greedy idea, spend 3 minutes trying to break it with a small input.
- **Exchange argument**: to prove greedy, show that swapping any other choice for yours never makes the answer worse.

## Logic puzzles (1 per day in Phase 0, then 2 per week)

Solve on paper. Answers are not given on purpose: argue until you are sure.

1. You have 8 balls; one is heavier. With a balance scale, find it in 2 weighings.
2. 100 doors, all closed. Pass k (k = 1..100) toggles every k-th door. Which doors end open, and why?
3. Two ropes each burn in 60 minutes, unevenly. Measure exactly 45 minutes.
4. A 3-litre and a 5-litre jug. Measure exactly 4 litres.
5. 25 horses, 5 per race, no timer. Minimum races to find the fastest 3?
6. A frog climbs 3 m up a 10 m well each day and slips 2 m each night. Days to escape?
7. 1000 bottles, one poisoned. Poison shows after 24 hours. Fewest testers to find it in 24 hours? (Hint: think in binary.)
8. You get 2 eggs and a 100-floor building. Find the highest safe floor with the fewest drops in the worst case.
9. Three boxes labelled "apples", "oranges", "mixed"; all labels are wrong. Pick one fruit from one box and fix all labels.
10. Prove: in any group of 6 people, there are 3 mutual friends or 3 mutual strangers.
11. A number line game: from 0, each move adds 1 or doubles. Fewest moves to reach 100? Work backward.
12. 12 coins, one is fake (heavier or lighter, unknown). Find it in 3 weighings.
13. Knights always tell truth, knaves always lie. A says "B is a knave." B says "A and I are the same type." What are they?
14. Sum of 1..n without a loop. Then: sum of squares. Why does each formula work?

More sources: Project Euler (math + code), Brilliant.org logic courses, "How to Solve It" by George Polya.
