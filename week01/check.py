"""Run tests for one day.

Usage:
    python3 check.py 1              # test your day01.py
    python3 check.py 1 --solutions  # test the reference answers
    python3 check.py all            # test days 1 to 6
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOLUTIONS = os.path.join(HERE, "..", "solutions", "week01")


def load(day, use_solutions):
    folder = SOLUTIONS if use_solutions else HERE
    path = os.path.join(folder, f"day{day:02d}.py")
    spec = importlib.util.spec_from_file_location(f"day{day:02d}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def in_place_dedupe(m, nums):
    k = m.remove_duplicates_sorted(nums)
    return k, nums[:k] if isinstance(k, int) else None


# Each test: (description, function that runs the call, expected value)
TESTS = {
    1: [
        ("sum_to_n(4)", lambda m: m.sum_to_n(4), 10),
        ("sum_to_n(1)", lambda m: m.sum_to_n(1), 1),
        ("sum_to_n(0)", lambda m: m.sum_to_n(0), 0),
        ("sum_to_n(-3)", lambda m: m.sum_to_n(-3), 0),
        ("sum_to_n(1000)", lambda m: m.sum_to_n(1000), 500500),
        ("count_digits(0)", lambda m: m.count_digits(0), 1),
        ("count_digits(7)", lambda m: m.count_digits(7), 1),
        ("count_digits(-405)", lambda m: m.count_digits(-405), 3),
        ("count_digits(1000000)", lambda m: m.count_digits(1000000), 7),
        ("is_prime(0)", lambda m: m.is_prime(0), False),
        ("is_prime(1)", lambda m: m.is_prime(1), False),
        ("is_prime(2)", lambda m: m.is_prime(2), True),
        ("is_prime(9)", lambda m: m.is_prime(9), False),
        ("is_prime(97)", lambda m: m.is_prime(97), True),
        ("is_prime(-7)", lambda m: m.is_prime(-7), False),
        ("is_prime(1000003)", lambda m: m.is_prime(1000003), True),
    ],
    2: [
        ("find_max([3,-1,7,2])", lambda m: m.find_max([3, -1, 7, 2]), 7),
        ("find_max([-5,-2])", lambda m: m.find_max([-5, -2]), -2),
        ("find_max([])", lambda m: m.find_max([]), None),
        ("reverse_in_place([1,2,3])", lambda m: m.reverse_in_place([1, 2, 3]), [3, 2, 1]),
        ("reverse_in_place([1,2,3,4])", lambda m: m.reverse_in_place([1, 2, 3, 4]), [4, 3, 2, 1]),
        ("reverse_in_place([])", lambda m: m.reverse_in_place([]), []),
        ("reverse is in place", lambda m: (lambda a: (m.reverse_in_place(a), a)[1])([1, 2]), [2, 1]),
        ("second_largest([5,1,5,3])", lambda m: m.second_largest([5, 1, 5, 3]), 3),
        ("second_largest([4,4])", lambda m: m.second_largest([4, 4]), None),
        ("second_largest([1])", lambda m: m.second_largest([1]), None),
        ("second_largest([-1,-2,-3])", lambda m: m.second_largest([-1, -2, -3]), -2),
        ("second_largest([1,2])", lambda m: m.second_largest([1, 2]), 1),
    ],
    3: [
        ("is_palindrome(Panama)", lambda m: m.is_palindrome("A man, a plan, a canal: Panama"), True),
        ("is_palindrome('race a car')", lambda m: m.is_palindrome("race a car"), False),
        ("is_palindrome('')", lambda m: m.is_palindrome(""), True),
        ("is_palindrome('.,')", lambda m: m.is_palindrome(".,"), True),
        ("is_palindrome('0P')", lambda m: m.is_palindrome("0P"), False),
        ("count_vowels('Hello World')", lambda m: m.count_vowels("Hello World"), 3),
        ("count_vowels('')", lambda m: m.count_vowels(""), 0),
        ("count_vowels('AEIOUxyz')", lambda m: m.count_vowels("AEIOUxyz"), 5),
        ("reverse_words(sky)", lambda m: m.reverse_words("  the sky   is blue "), "blue is sky the"),
        ("reverse_words('one')", lambda m: m.reverse_words("one"), "one"),
        ("reverse_words('   ')", lambda m: m.reverse_words("   "), ""),
    ],
    4: [
        ("char_frequency('aab')", lambda m: m.char_frequency("aab"), {"a": 2, "b": 1}),
        ("char_frequency('')", lambda m: m.char_frequency(""), {}),
        ("first_unique_index('leetcode')", lambda m: m.first_unique_index("leetcode"), 0),
        ("first_unique_index('loveleetcode')", lambda m: m.first_unique_index("loveleetcode"), 2),
        ("first_unique_index('aabb')", lambda m: m.first_unique_index("aabb"), -1),
        ("first_unique_index('')", lambda m: m.first_unique_index(""), -1),
        ("has_duplicate([1,2,3,1])", lambda m: m.has_duplicate([1, 2, 3, 1]), True),
        ("has_duplicate([1,2,3])", lambda m: m.has_duplicate([1, 2, 3]), False),
        ("has_duplicate([])", lambda m: m.has_duplicate([]), False),
        ("has_duplicate(big, no dups)", lambda m: m.has_duplicate(list(range(200000))), False),
    ],
    5: [
        ("gcd(12,18)", lambda m: m.gcd(12, 18), 6),
        ("gcd(7,13)", lambda m: m.gcd(7, 13), 1),
        ("gcd(0,5)", lambda m: m.gcd(0, 5), 5),
        ("gcd(5,0)", lambda m: m.gcd(5, 0), 5),
        ("gcd(1071,462)", lambda m: m.gcd(1071, 462), 21),
        ("fizzbuzz(5)", lambda m: m.fizzbuzz(5), ["1", "2", "Fizz", "4", "Buzz"]),
        ("fizzbuzz(15)[-1]", lambda m: m.fizzbuzz(15)[-1], "FizzBuzz"),
        ("fizzbuzz(0)", lambda m: m.fizzbuzz(0), []),
        ("digital_root(38)", lambda m: m.digital_root(38), 2),
        ("digital_root(0)", lambda m: m.digital_root(0), 0),
        ("digital_root(9)", lambda m: m.digital_root(9), 9),
        ("digital_root(99999)", lambda m: m.digital_root(99999), 9),
    ],
    6: [
        ("merge_sorted([1,4,7],[2,3,9])", lambda m: m.merge_sorted([1, 4, 7], [2, 3, 9]), [1, 2, 3, 4, 7, 9]),
        ("merge_sorted([],[1])", lambda m: m.merge_sorted([], [1]), [1]),
        ("merge_sorted([1,1],[1])", lambda m: m.merge_sorted([1, 1], [1]), [1, 1, 1]),
        ("merge_sorted([],[])", lambda m: m.merge_sorted([], []), []),
        ("remove_duplicates_sorted([1,1,2,3,3])", lambda m: in_place_dedupe(m, [1, 1, 2, 3, 3]), (3, [1, 2, 3])),
        ("remove_duplicates_sorted([])", lambda m: in_place_dedupe(m, []), (0, [])),
        ("remove_duplicates_sorted([2,2,2])", lambda m: in_place_dedupe(m, [2, 2, 2]), (1, [2])),
        ("is_subsequence('ace','abcde')", lambda m: m.is_subsequence("ace", "abcde"), True),
        ("is_subsequence('aec','abcde')", lambda m: m.is_subsequence("aec", "abcde"), False),
        ("is_subsequence('','abc')", lambda m: m.is_subsequence("", "abc"), True),
        ("is_subsequence('a','')", lambda m: m.is_subsequence("a", ""), False),
    ],
}


def run_day(day, use_solutions):
    mod = load(day, use_solutions)
    passed = 0
    for desc, call, expected in TESTS[day]:
        try:
            got = call(mod)
        except Exception as e:  # show the error, keep going
            got = f"ERROR: {type(e).__name__}: {e}"
        if got == expected:
            passed += 1
            print(f"  PASS  {desc}")
        else:
            print(f"  FAIL  {desc}\n        expected {expected!r}\n        got      {got!r}")
    total = len(TESTS[day])
    print(f"Day {day}: {passed}/{total} passed\n")
    return passed == total


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    use_solutions = "--solutions" in args
    target = args[0]
    days = sorted(TESTS) if target == "all" else [int(target)]
    ok = all([run_day(d, use_solutions) for d in days])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
