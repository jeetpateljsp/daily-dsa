"""Day 3: Strings.

Each function shows the method as comments: restate -> examples -> plan -> code -> trace -> cost.
Read top to bottom, then close this file and re-type it from memory.

New idea today: Python strings are IMMUTABLE (they cannot be changed after creation).
Every `s + "x"` builds a brand-new string. So:
  - read characters with indexes, do not copy the string when you do not need to;
  - to build a string piece by piece, collect pieces in a list, then "".join(pieces).
"""


def is_palindrome(s):
    """True if s reads the same both ways, ignoring case and non-letter/digit chars."""
    # 1. Restate: compare the first useful char with the last useful char, moving inward.
    #    "Useful" = letter or digit (str.isalnum()). Compare lower-case versions.
    # 2. Examples:
    #    "A man, a plan, a canal: Panama" -> True   (normal)
    #    "race a car"                     -> False  ("raceacar" backward is "racaecar")
    #    ""                               -> True   (edge: nothing to mismatch)
    #    ".,"                             -> True   (edge: no useful chars at all)
    #    "0P"                             -> False  (edge: digits count; '0' != 'p')
    # 3. Brute force: build a cleaned copy, compare with its reverse.
    #    cleaned = "".join(c.lower() for c in s if c.isalnum()); return cleaned == cleaned[::-1]
    #    Correct, O(n) time, but O(n) extra space for the copy.
    # 4. Better: two pointers on the original string, O(1) extra space.
    #    Each loop step does exactly ONE thing: skip left, skip right, or compare.
    #    One action per step keeps the logic simple and avoids nested while loops.
    # Invariant: s[:lo] and s[hi+1:] already match as mirror images (useful chars only).
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if not s[lo].isalnum():
            lo += 1                           # skip junk on the left
        elif not s[hi].isalnum():
            hi -= 1                           # skip junk on the right
        elif s[lo].lower() != s[hi].lower():
            return False                      # mismatch: not a palindrome
        else:
            lo += 1                           # match: move both inward
            hi -= 1
    return True
    # 5. Trace "0P": lo=0 '0', hi=1 'P', both alnum, '0' != 'p' -> False.
    #    Trace ".,": lo=0 '.' not alnum -> lo=1; 1 < 1 is False -> True.
    # 6. Cost: each step moves lo or hi (or returns), so at most n steps -> O(n) time, O(1) space.


def count_vowels(s):
    """Return the number of vowels (a, e, i, o, u, any case)."""
    # 1. Restate: count characters that belong to the vowel group.
    # 2. Examples: "Hello World" -> e, o, o -> 3;  "" -> 0;  "AEIOUxyz" -> 5.
    # 3. Plan: put vowels in a SET (lookup is O(1)), loop over s, count hits.
    #    Include upper-case in the set so no .lower() call is needed per character.
    vowels = set("aeiouAEIOU")
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count
    # 4. Cost: O(n) time, O(1) space (the set has a fixed 10 items, no matter how long s is).
    # Note: `ch in "aeiouAEIOU"` also works and is fast here because the string is tiny.
    # The set habit matters when the lookup group is large: set is O(1), list/string is O(k).


def reverse_words(s):
    """Reverse word order; output has single spaces and no leading/trailing spaces."""
    # 1. Restate: split s into words, put them in backward order, join with one space.
    # 2. Examples:
    #    "  the sky   is blue " -> "blue is sky the"  (extra spaces vanish)
    #    "one"                  -> "one"
    #    "   "                  -> ""                 (edge: no words)
    # 3. Plan:
    #    - s.split() with NO argument splits on any run of spaces and drops empty pieces.
    #      (s.split(" ") would keep empty strings: "a  b".split(" ") -> ['a', '', 'b'].)
    #    - Reverse the word list in place with two pointers (same as Day 2).
    #    - " ".join(words) glues them with single spaces.
    words = s.split()
    lo, hi = 0, len(words) - 1
    while lo < hi:
        words[lo], words[hi] = words[hi], words[lo]
        lo += 1
        hi -= 1
    return " ".join(words)
    # 4. Trace "  the sky   is blue ":
    #    split -> ['the', 'sky', 'is', 'blue']
    #    swap 0,3 -> ['blue', 'sky', 'is', 'the']; swap 1,2 -> ['blue', 'is', 'sky', 'the']
    #    join -> "blue is sky the"
    # 5. Cost: O(n) time, O(n) space (the word list holds all characters).
    # Interview follow-up: "do it with O(1) extra space on a char array".
    #    Trick: reverse the whole array, then reverse each word. Try it on paper:
    #    "the sky" -> reverse all -> "yks eht" -> reverse each word -> "sky the".
