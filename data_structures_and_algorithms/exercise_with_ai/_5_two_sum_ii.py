# Two Sum II - Input Array Is Sorted (LeetCode 167, Medium)

# Given a 1-indexed array of integers numbers that is already sorted in
# non-decreasing order, find two numbers such that they add up to a specific
# target number.

# Return the indices of the two numbers, index1 and index2, as a list
# [index1, index2], where 1 <= index1 < index2 <= len(numbers).

# The tests are generated such that there is exactly one solution.
# You may not use the same element twice.

# Your solution must use only constant extra space.

# Example 1

# Input:  numbers = [2, 7, 11, 15], target = 9
# Output: [1, 2]

# Example 2

# Input:  numbers = [2, 3, 4], target = 6
# Output: [1, 3]

# Example 3

# Input:  numbers = [-1, 0], target = -1
# Output: [1, 2]

# Constraints
# - 2 <= len(numbers) <= 3 * 10^4
# - -1000 <= numbers[i] <= 1000
# - numbers is sorted in non-decreasing order
# - -1000 <= target <= 1000


def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    left = 0
    right = len(numbers) - 1
    while left < right:
        _sum = numbers[left] + numbers[right]
        if _sum > target:
            right -= 1
        elif _sum < target:
            left += 1
        else:
            return [left + 1, right + 1]


# Log (2026-12-05)
# Pattern: two pointers (from both ends towards the middle)
# Mistakes: left and right reassigned inside the loop, losing each move
# Complexity: time O(n), space O(1)


def two_sums_ii_redo(numbers: list, target: int) -> list[int, int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        _sum = numbers[left] + numbers[right]
        if _sum > target:
            right -= 1
        elif _sum < target:
            left += 1
        else:
            return [left + 1, right + 1]
