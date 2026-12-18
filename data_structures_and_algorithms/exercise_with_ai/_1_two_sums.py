# Given an array of integers nums and an integer target, return the indices of the two numbers that add up to target.
# You may assume that each input has exactly one solution,
# and you may not use the same element twice.
# You can return the answer in any order.

# Example

# Input:  nums = [2, 7, 11, 15], target = 9
# Output: [0, 1]

# (Because nums[0] + nums[1] == 9.)


def two_sums_with_set(nums: list[int], target: int) -> list:
    seen = set()
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [i, nums.index(diff)]
        else:
            seen.add(n)


# print(two_sums_with_set([3, 3], 6))


def two_sums_with_dict(nums: list[int], target: int) -> list:
    seen = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [i, seen[diff]]
        else:
            seen[n] = i


def two_sums_set_redo(nums: list, target: int):

    seen = set()
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [i, nums.index(diff)]
        else:
            seen.add(n)


def two_sums_dict_redo(nums: list, target: int):

    seen = {}
    for i, n in enumerate(nums):
        diff = target - n
        if diff in seen:
            return [i, seen[diff]]
        else:
            seen[n] = i
