# Daily DSA: Beginner to Expert

A daily plan to learn Data Structures & Algorithms (DSA) and train logical thinking.

- Language: Python 3 (simple syntax, so focus stays on logic).
- Time: 1 to 2 hours per day, 6 days a week, about 24 weeks.
- Rule: one day missed is fine. Two days missed in a row is not.

## Files

| File | What it is |
|------|------------|
| [ROADMAP.md](ROADMAP.md) | 7 phases, week by week, with exit tests for each phase |
| [THINKING.md](THINKING.md) | The step-by-step method for solving any problem |
| [PATTERNS.md](PATTERNS.md) | Core patterns with code templates |
| [PROBLEMS.md](PROBLEMS.md) | Ordered problem list (LeetCode) per phase |
| [TRACKER.md](TRACKER.md) | Daily log and mistake log. Fill it every day |
| [week01/](week01/) | Runnable Week 1 exercises with automatic checks |
| [solutions/](solutions/) | Answers. Open only after a real attempt |

## Start today

```bash
cd week01
python3 check.py 1        # runs Day 1 tests against your code (all fail at first)
# edit day01.py until all tests pass
python3 check.py 1 --solutions   # see that the reference answers pass
```

## Daily routine (90 minutes)

1. **10 min: Review.** Re-solve one old problem from memory (spaced repetition: revisit after 1, 3, 7, 21 days).
2. **15 min: Learn.** Read the day's topic in PATTERNS.md.
3. **50 min: Solve.** 1 to 3 new problems, using the THINKING.md method.
4. **15 min: Log.** Write in TRACKER.md: what pattern, what mistake, what you would do faster.

## Rules that make you an expert

- **Think before typing.** Write the plan in comments first. No plan, no code.
- **Time box.** Stuck 25 minutes with no progress: read one hint only. Stuck 45 minutes: read the solution, then close it and re-code from memory the next day.
- **Say the complexity.** Every solution ends with its time and space cost (Big-O: how cost grows as input grows).
- **Brute force first.** A slow correct answer beats a fast wrong one. Then improve.
- **Test by hand.** Trace your code on a small input with pen and paper before running it.
- **Explain it.** If you cannot explain the solution in 3 sentences, you do not own it yet.
