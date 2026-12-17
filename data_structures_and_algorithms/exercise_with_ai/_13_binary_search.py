def binary_search(nums: list, n: int) -> bool:
    left, right = 0, len(nums) - 1

    while left <= right:
        mid_idx = int((right + left) / 2)
        mid = nums[mid_idx]
        if n == mid:
            return True
        if n > mid:
            left = mid_idx + 1
        else:
            right = mid_idx - 1

    return False


print(binary_search([1, 3], 2))


# Log (2026-12-17)
# Pattern: binary search (halve the range each step)
# Mistakes: left = mid_idx never moved (infinite loop); `left < right` skipped the last element
# Complexity: time O(log n), space O(1)
