# LeetCode 219. Contains Duplicate II (Easy)
# Given an integer array nums and an integer k, return true if there are two
# distinct indices i and j in the array such that nums[i] == nums[j] and
# abs(i - j) <= k.

# Example 1
# Input: nums = [1,2,3,1], k = 3
# Output: true

# Example 2
# Input: nums = [1,0,1,1], k = 1
# Output: true

# Example 3
# Input: nums = [1,2,3,1,2,3], k = 2
# Output: false

# Constraints:

# 1 <= nums.length <= 10^5
# -10^9 <= nums[i] <= 10^9
# 0 <= k <= 10^5


def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    seen = {}
    for i, n in enumerate(nums):
        if n not in seen:
            seen[n] = i
        else:
            if abs(i - seen[n]) <= k:
                return True
            else:
                seen[n] = i
                continue
    return False


def contains_nearby_duplicate_set(nums: list[int], k: int) -> bool:
    seen = set()
    for i, n in enumerate(nums):
        if n in seen:
            return True
        else:
            seen.add(n)
            if len(seen) > k:
                seen.remove(nums[i - k])

    return False


print(contains_nearby_duplicate_set([3, 2, 4, 4], 1))


# Log (2026-12-16)
# Pattern: fixed-size sliding window with a hash set (also: hash map of last index).
# Mistakes: returned on the first duplicate even when too far; kept the first
#   index instead of the latest; set version: nums.index() (first occurrence,
#   O(n) in loop), seen.pop() removes a random item, removed the position i-k
#   instead of the value nums[i-k].
# Complexity: time O(n) both; space O(n) dict, O(k) set window.
