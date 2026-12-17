# LeetCode 283. Move Zeroes (Easy)
# Given an integer array nums, move all 0's to the end of it
# while maintaining the relative order of the non-zero elements.
# Note that you must do this in-place without making a copy of the array.

# Example 1
# Input: nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]

# Example 2
# Input: nums = [0]
# Output: [0]

# Constraints:

# 1 <= nums.length <= 10^4
# -2^31 <= nums[i] <= 2^31 - 1

# Follow up: could you minimize the total number of operations done?


def move_zeroes_brute_force(nums: list[int]) -> None:
    """Modify nums in-place. Return nothing."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == 0 and nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]


def move_zeroes_double_pointer(nums: list[int]) -> None:
    """Modify nums in-place. Return nothing."""
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            if read != write:
                nums[read], nums[write] = nums[write], nums[read]
            write += 1


# Log (2026-12-11)
# Pattern: two pointers, same direction (read/write, fast & slow); brute force first.
# Mistakes: brute force lost the order (zero check outside the inner loop); in the
#   two-pointer version moved write on a zero instead of on a non-zero.
# Complexity: brute force time O(n^2), space O(1); two pointers time O(n), space O(1).


def move_zeroes_redo(nums: list[int]) -> None:
    write = 0
    for read in range(len(nums)):
        if nums[read] != 0:
            if nums[read] != nums[write]:
                nums[read], nums[write] = nums[write], nums[read]
            write += 1


def move_zeroes_redo2(nums: list[int]) -> None:
    read, write = 0, 1
    while write < len(nums):
        if nums[read] != 0:
            read += 1
        else:
            if nums[read] != nums[write]:
                nums[read], nums[write] = nums[write], nums[read]
                read += 1

        write += 1
