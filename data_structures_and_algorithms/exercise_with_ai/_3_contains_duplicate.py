# Given an integer array nums, return True if any value appears at least twice
# in the array, and return False if every element is distinct.

# Example 1

# Input:  nums = [1, 2, 3, 1]
# Output: True

# (The value 1 appears at index 0 and at index 3.)

# Example 2

# Input:  nums = [1, 2, 3, 4]
# Output: False

# Example 3

# Input:  nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
# Output: True

# Constraints
# - 1 <= len(nums) <= 10^5
# - -10^9 <= nums[i] <= 10^9


def contains_duplicate(nums: list[int]) -> bool:

    seen = set()
    for n in nums:
        if n in seen:
            return True
        else:
            seen.add(n)
    return False


nums = [1, 2, 3, 1]
print(contains_duplicate(nums))


# Log (2026-12-01)
# Pattern: hash set, "have I already seen it?" (membership only, no value needed).
# Mistakes: none blocking; used index i only to read nums[i] (iterate values instead).
# Complexity: time O(n); space O(n), values can all be distinct (unlike 26 letters).
