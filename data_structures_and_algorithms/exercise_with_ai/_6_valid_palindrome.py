# Valid Palindrome (LeetCode 125, Easy)

# A phrase is a palindrome if, after converting all uppercase letters into
# lowercase letters and removing all non-alphanumeric characters, it reads the
# same forward and backward. Alphanumeric characters include letters and numbers.

# Given a string s, return True if it is a palindrome, or False otherwise.

# Example 1

# Input:  s = "A man, a plan, a canal: Panama"
# Output: True      ("amanaplanacanalpanama")

# Example 2

# Input:  s = "race a car"
# Output: False     ("raceacar")

# Example 3

# Input:  s = " "
# Output: True      (nothing is left, and an empty string is a palindrome)

# Constraints
# - 1 <= len(s) <= 2 * 10^5
# - s consists only of printable ASCII characters

# Goal: constant extra space.

import re


def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left <= right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


def is_palindrome_regex(s: str) -> bool:
    pattern = re.compile("[A-Za-z0-9]")
    left, right = 0, len(s) - 1
    while left <= right:
        if not re.findall(pattern, s[left]):
            left += 1
            continue
        if not re.findall(pattern, s[right]):
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


# Log (2026-12-05)
# Pattern: two pointers, skipping non-valid characters
# Mistakes: s.lower() on the whole string inside the loop (O(n^2))
# Complexity: time O(n), space O(1)


def is_palindrome_redo(s: str) -> bool:
    left, right = 0, len(s) - 1
    pattern = re.compile("[0-9A-Za-z]")
    while left <= right:
        if not re.match(pattern, s[left]):
            left += 1
            continue
        if not re.match(pattern, s[right]):
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True
