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
