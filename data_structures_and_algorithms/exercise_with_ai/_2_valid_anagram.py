# Given two strings s and t, return True if t is an anagram of s, and False otherwise.
# An anagram is a word formed by rearranging the letters of another word,
# using all the original letters exactly once.

# Example 1

# Input:  s = "anagram", t = "nagaram"
# Output: True

# Example 2

# Input:  s = "rat", t = "car"
# Output: False

# Constraints
# - 1 <= len(s), len(t) <= 5 * 10^4
# - s and t contain only lowercase English letters.

# Follow-up (only after it works): what would change if the inputs could contain
# any Unicode character?


def dict_count(s: str) -> dict:
    seen = {}
    for char in s:
        if char in seen:
            seen[char] += 1
        else:
            seen[char] = 1
    return seen


def is_anagram_two_dict(s: str, t: str):  # -> bool:
    if len(s) != len(t):
        return False

    seen_s = dict_count(s)
    seen_t = dict_count(t)
    return seen_t == seen_s


def is_anagram_one_dict(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    seen = dict_count(s)

    for char in t:
        if char not in seen:
            return False
        seen[char] -= 1
        if seen[char] < 0:
            return False

    return True


# Redo (2026-12-01)
def valid_anagram_redo(s, t):

    if len(s) != len(t):
        return False

    seen = {}
    for char in s:
        if char in seen:
            seen[char] += 1
        else:
            seen[char] = 1

    for char in t:
        if char in seen:
            seen[char] -= 1
            if seen[char] < 0:
                return False
        else:
            return False

    return True


# Log (2026-11-30)
# Pattern: hash map as a counter (value = how many times), vs Two Sum (value = index).
# Mistakes: started with a palindrome check (read the statement first); "char in t"
#   ignored counts ("aab" vs "abb"); redundant "if" right after a return.
# Complexity: time O(n); space O(1), at most 26 keys (O(k) with any Unicode).
#   One-dict version: equal lengths + count never below zero => all counts end at 0.
