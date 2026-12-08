# 3Sum (LeetCode 15, Medium)
#
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.
# Notice that the solution set must not contain duplicate triplets.
# The order of the output and the order of the triplets does not matter.

# Example 1
# Input: nums = [-1,0,1,2,-1,-4]
# Output: [[-1,-1,2],[-1,0,1]]
# Explanation:
# nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
# nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
# nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
# The distinct triplets are [-1,0,1] and [-1,-1,2].

# Example 2
# Input: nums = [0,1,1]
# Output: []
# Explanation: The only possible triplet does not sum up to 0.

# Example 3
# Input: nums = [0,0,0]
# Output: [[0,0,0]]
# Explanation: The only possible triplet sums up to 0.

# Constraints:

# 3 <= len(nums) <= 3000
# -10^5 <= nums[i] <= 10^5


def three_sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    left = 0
    out = []
    tmp = None

    while left < len(nums):
        if tmp == nums[left]:
            left += 1
            continue
        mid = left + 1
        right = len(nums) - 1
        while mid < right:
            triplette = [nums[left], nums[mid], nums[right]]
            if sum(triplette) == 0:
                out.append(triplette)
                mid += 1
                right -= 1
                while nums[mid - 1] == nums[mid] and mid < right:
                    mid += 1
            elif nums[left] > -(nums[mid] + nums[right]):
                right -= 1
            else:
                mid += 1
        tmp = nums[left]
        left += 1

    return out


# Log (2026-12-08)
# 1. Sort the numbers.
# 2. Fix the first one, and look for the opposite sum with the other two.
# 3. Two fingers at the ends of the rest: sum too big, move the right one;
#    too small, move the left one.
# 4. Do not repeat: skip equal values, for both the first and the second.
# Pattern: sort + two pointers
# Mistakes: `continue` without moving the pointer (infinite loop); `if` instead
#   of `while` to skip duplicates
# Complexity: time O(n^2), space: to review
