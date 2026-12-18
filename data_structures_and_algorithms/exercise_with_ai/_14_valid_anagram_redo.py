# LeetCode 242. Valid Anagram (Easy)
# Given two strings s and t, return True if t is an anagram of s,
# and False otherwise.
# An anagram uses exactly the same letters, each the same number of times.

# Example 1
# Input: s = "anagram", t = "nagaram"
# Output: True

# Example 2
# Input: s = "rat", t = "car"
# Output: False

# Constraints:

# 1 <= s.length, t.length <= 5 * 10^4
# s and t consist of lowercase English letters.


def seen_dict(s):
    seen = {}
    for cs in s:
        if cs in seen:
            seen[cs] += 1
        else:
            seen[cs] = 1

    return seen


def is_anagram(s: str, t: str) -> bool:

    seen_s = seen_dict(s)
    seen_t = seen_dict(t)

    return seen_s == seen_t
