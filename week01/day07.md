# Day 7: Review + Big-O quiz

## Part 1: Review (40 min)
Delete your Day 1 to Day 6 code. Re-write every function from memory. Run the checks.

## Part 2: Big-O quiz (20 min)
Give time cost for each. Answers: `solutions/week01/day07.md`.

1. ```python
   for i in range(n):
       print(i)
   ```
2. ```python
   for i in range(n):
       for j in range(n):
           print(i, j)
   ```
3. ```python
   for i in range(n):
       for j in range(i, n):
           print(i, j)
   ```
4. ```python
   i = 1
   while i < n:
       i *= 2
   ```
5. ```python
   for i in range(n):
       pass
   for j in range(n):
       pass
   ```
6. ```python
   for i in range(n):
       j = 1
       while j < n:
           j *= 2
   ```
7. ```python
   x in my_list     # my_list has n items
   x in my_set      # my_set has n items
   ```
8. ```python
   def f(n):
       if n <= 1:
           return 1
       return f(n - 1) + f(n - 1)
   ```
9. ```python
   for i in range(100):
       print(i)       # n is not used
   ```
10. ```python
    nums.sort()       # nums has n items
    for x in nums:
        print(x)
    ```
11. ```python
    s = ""
    for ch in text:   # text has n characters
        s = s + ch    # strings are immutable in Python
    ```
12. ```python
    def g(n):
        if n <= 1:
            return
        g(n // 2)
        g(n // 2)
        for i in range(n):
            pass
    ```

## Part 3: Logic
Solve puzzles 1 to 3 from THINKING.md. Write your reasoning, not only the answer.
