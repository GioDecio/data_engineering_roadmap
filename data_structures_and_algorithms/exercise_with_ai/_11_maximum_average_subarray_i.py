# LeetCode 643. Maximum Average Subarray I (Easy)
# You are given an integer array nums consisting of n elements, and an integer k.
# Find a contiguous subarray whose length is equal to k that has the maximum
# average value and return this value.
# Any answer with a calculation error less than 10^-5 will be accepted.

# Example 1
# Input: nums = [1,12,-5,-6,50,3], k = 4
# Output: 12.75000
# Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75

# Example 2
# Input: nums = [5], k = 1
# Output: 5.00000

# Constraints:

# n == nums.length
# 1 <= k <= n <= 10^5
# -10^4 <= nums[i] <= 10^4


def find_max_average_ineff(nums: list[int], k: int) -> float:
    left, right = 0, k - 1
    _sum = float("-inf")
    while right < len(nums):
        _sum = max(_sum, sum(nums[left : right + 1]))
        left += 1
        right += 1

    return _sum / k


def find_max_average(nums: list[int], k: int) -> float:

    if len(nums) == 1:
        return float(nums[0])

    if k == 1:
        return max(nums)

    left, right = 0, k - 1
    _sum = float("-inf")
    # window_sum = sum(nums[left + 1 : right])
    window_sum = sum(nums[i] for i in range(left + 1, right))  # generator

    while right < len(nums):
        _sum = max(_sum, window_sum + nums[right] + nums[left])
        left += 1
        right += 1

        window_sum = window_sum - nums[left] + nums[right - 1]

    return _sum / k


nums, k = [3, -1, 7], 1
print(find_max_average(nums, k))
