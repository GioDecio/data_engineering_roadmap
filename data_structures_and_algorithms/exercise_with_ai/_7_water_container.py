# You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).
# Find two lines that together with the x-axis form a container, such that the container contains the most water.
# Return the maximum amount of water a container can store.
# Notice that you may not slant the container.

# Example 1
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49
# Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. In this case, the max area of water (blue section) the container can contain is 49.

# Example 2
# Input: height = [1,1]
# Output: 1

# Constraints:

# n == height.length
# 2 <= n <= 105
# 0 <= height[i] <= 104


def most_water_container(heights: list) -> int:
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        area = (right - left) * min(heights[left], heights[right])
        best = max(area, best)

        if heights[left] > heights[right]:
            right -= 1
        else:
            left += 1

    return best


# Log (2026-12-07)
# Pattern: two pointers (from both ends towards the middle)
# Mistakes: separate ifs instead of elif; kept the last area instead of the best one
# Complexity: time O(n), space O(1)


def most_water_container_redo(heights: list) -> int:

    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        area = (right - left) * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] >= heights[right]:
            right -= 1
        else:
            left += 1

    return best


# Redo (2026-12-14): compared with the current area instead of best, so the max was lost
