# Given an array of integers nums and an integer target, return the indices of the two numbers that add up to target.
# You may assume that each input has exactly one solution, and you may not use the same element twice. You can return the answer in any order.

# Example

# Input:  nums = [2, 7, 11, 15], target = 9
# Output: [0, 1]

# (Because nums[0] + nums[1] == 9.)


def two_sums(nums: list[int], target: int) -> tuple[int]:
    output = []
    for i, n in enumerate(nums):
        diff = target - n
        if diff in nums:
            output.append(i)
            idx = nums.index(diff)
            output.append(idx)

            return tuple(output)


print(two_sums([2, 7, 11, 15], 9))
