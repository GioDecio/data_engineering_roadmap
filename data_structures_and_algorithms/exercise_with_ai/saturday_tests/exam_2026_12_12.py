# Saturday test, 12 Dec 2026
# Timed: 45 minutes in total. No hints until time is up.
# Suggested split: Problem 1 about 20 min, Problem 2 about 25 min.
# Not finishing Problem 2 is fine: write down how far you got.
# At the end, say the time and space complexity of each solution out loud.

import time

import pytest

# ---------------------------------------------------------------------------
# Problem 1 (Easy)
# ---------------------------------------------------------------------------
# You are given an array prices where prices[i] is the price of a given stock
# on the ith day. You want to maximize your profit by choosing a single day to
# buy one stock and choosing a different day in the future to sell that stock.
# Return the maximum profit you can achieve from this transaction.
# If you cannot achieve any profit, return 0.
#
# Example 1
# Input: prices = [7,1,5,3,6,4]
# Output: 5
#
# Example 2
# Input: prices = [7,6,4,3,1]
# Output: 0
#
# Constraints:
# 1 <= prices.length <= 10^5
# 0 <= prices[i] <= 10^4


def max_profit(prices: list[int]) -> int:
    buy, sell = 0, 1
    profit = 0
    while sell < len(prices):
        if prices[buy] > prices[sell]:
            buy = sell
        else:
            profit = max(prices[sell] - prices[buy], profit)
        sell += 1

    return profit


# ---------------------------------------------------------------------------
# Problem 2 (Medium)
# ---------------------------------------------------------------------------
# You are given an integer array height of length n. There are n vertical
# lines drawn such that the two endpoints of the ith line are (i, 0) and
# (i, height[i]). Find two lines that, together with the x-axis, form a
# container that holds the most water.
# Return the maximum amount of water a container can store.
# You may not slant the container.
#
# Example 1
# Input: height = [1,8,6,2,5,4,8,3,7]
# Output: 49
#
# Example 2
# Input: height = [1,1]
# Output: 1
#
# Constraints:
# n == height.length
# 2 <= n <= 10^5
# 0 <= height[i] <= 10^4


def max_area(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1

    area = (right - left) * min(heights[right], heights[left])

    while left <= right:
        if heights[left] >= heights[right]:
            area = max(area, (right - left) * heights[right])
            right -= 1
        else:
            area = max(area, (right - left) * heights[left])
            left += 1

    return area


def max_area2(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1
    area = 0

    while left < right:
        area = max(area, (right - left) * min(heights[right], heights[left]))
        if heights[left] >= heights[right]:
            right -= 1
        else:
            left += 1

    return area


# ---------------------------------------------------------------------------
# Tests (run: uv run pytest exam_2026_12_12.py)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "prices, expected",
    [
        pytest.param([7, 1, 5, 3, 6, 4], 5, id="example_1"),
        pytest.param([7, 6, 4, 3, 1], 0, id="example_2_always_falling"),
        pytest.param([5], 0, id="single_day"),
        pytest.param([1, 2], 1, id="two_days_gain"),
        pytest.param([2, 1], 0, id="two_days_loss"),
        pytest.param([3, 3, 3], 0, id="flat"),
        pytest.param([1, 2, 3, 4, 5], 4, id="always_rising"),
        pytest.param([3, 2, 6, 5, 0, 3], 4, id="lowest_comes_too_late"),
        pytest.param([2, 4, 1], 2, id="min_after_the_peak"),
        pytest.param([9, 1, 4, 2, 8], 7, id="best_buy_is_not_first_price"),
        pytest.param([3, 5, 1, 4], 3, id="new_min_after_a_peak"),
        pytest.param([4, 3, 2, 1, 5], 4, id="staircase_down_then_spike"),
        pytest.param([2, 1, 2, 1, 0, 1, 2], 2, id="zigzag_down_to_zero"),
        pytest.param([1, 4, 2, 7], 6, id="dip_in_the_middle"),
        pytest.param([10, 1, 10, 1, 10], 9, id="repeated_valleys"),
        pytest.param([0, 0, 0], 0, id="all_zeros"),
        pytest.param([6, 1, 3, 2, 4, 7], 6, id="sell_on_last_day"),
        pytest.param([2, 9, 0, 5], 7, id="early_window_beats_later_min"),
        pytest.param([5, 10, 0, 4], 5, id="first_window_is_best"),
        pytest.param([7, 2, 8, 1, 3], 6, id="best_before_lowest_price"),
        pytest.param([8, 3, 6, 1, 6], 5, id="lower_min_gives_better_profit"),
        pytest.param([2, 1, 4], 3, id="min_is_second_day"),
        pytest.param([10_000, 0], 0, id="extreme_drop"),
        pytest.param([0, 10_000], 10_000, id="extreme_rise"),
        pytest.param([1, 1, 2], 1, id="repeated_min"),
        pytest.param([4, 7, 4, 9], 5, id="min_comes_back"),
        pytest.param([5, 4, 3, 6, 2, 1, 7, 0], 6, id="lowest_on_last_day"),
        pytest.param(list(range(100_000)), 99_999, id="max_length_rising"),
        pytest.param(list(range(100_000, 0, -1)), 0, id="max_length_falling"),
    ],
)
def test_max_profit(prices, expected):
    assert max_profit(prices) == expected


def _brute_force_profit(prices):
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best


@pytest.mark.parametrize("seed", range(300))
def test_max_profit_random_vs_brute_force(seed):
    import random

    rng = random.Random(seed)
    prices = [rng.randint(0, 20) for _ in range(rng.randint(1, 25))]
    assert max_profit(prices) == _brute_force_profit(prices), prices


def test_max_profit_input_is_not_modified():
    prices = [7, 1, 5, 3, 6, 4]
    max_profit(prices)
    assert prices == [7, 1, 5, 3, 6, 4]


@pytest.mark.parametrize(
    "heights, expected",
    [
        pytest.param([1, 8, 6, 2, 5, 4, 8, 3, 7], 49, id="example_1"),
        pytest.param([1, 1], 1, id="example_2_two_equal_lines"),
        pytest.param([1, 2], 1, id="two_lines_different"),
        pytest.param([0, 0], 0, id="two_zeros"),
        pytest.param([0, 5], 0, id="one_zero_line"),
        pytest.param([4, 3, 2, 1, 4], 16, id="equal_ends_are_best"),
        pytest.param([1, 2, 1], 2, id="short_ends_tall_middle"),
        pytest.param([1, 2, 3, 4, 5], 6, id="always_rising"),
        pytest.param([5, 4, 3, 2, 1], 6, id="always_falling"),
        pytest.param([3, 3, 3, 3], 9, id="all_equal"),
        pytest.param([1, 3, 2, 5, 25, 24, 5], 24, id="tall_pair_close_together"),
        pytest.param([2, 3, 4, 5, 18, 17, 6], 17, id="tall_neighbours"),
        pytest.param([1, 8, 100, 2, 100, 4, 8, 3, 7], 200, id="two_towers_inside"),
        pytest.param([10, 1, 1, 1, 1, 1, 10], 60, id="wide_beats_tall"),
        pytest.param([1, 1000, 1000, 1], 1000, id="tall_but_adjacent"),
        pytest.param([6, 0, 0, 0, 0, 9], 30, id="zeros_in_the_middle"),
        pytest.param([10_000] * 100_000, 10_000 * 99_999, id="max_length_all_equal"),
    ],
)
def test_max_area(heights, expected):
    assert max_area(heights) == expected


def _brute_force_area(heights):
    best = 0
    for left in range(len(heights)):
        for right in range(left + 1, len(heights)):
            best = max(best, (right - left) * min(heights[left], heights[right]))
    return best


@pytest.mark.parametrize("seed", range(300))
def test_max_area_random_vs_brute_force(seed):
    import random

    rng = random.Random(seed)
    heights = [rng.randint(0, 20) for _ in range(rng.randint(2, 25))]
    assert max_area(heights) == _brute_force_area(heights), heights


def test_max_area_input_is_not_modified():
    heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    max_area(heights)
    assert heights == [1, 8, 6, 2, 5, 4, 8, 3, 7]


# ---------------------------------------------------------------------------
# Notes
# ---------------------------------------------------------------------------
# Log (2026-12-12)
# Result: blank mind (brain fog, not timer anxiety); neither solved alone in 45 min,
#   both solved after time with guiding questions.
# Problem 1, max profit
#   Pattern: sliding window, two pointers moving the same way (buy, sell)
#   Mistakes: converging pointers at first; left += 1 instead of buy = sell
#   Complexity: time O(n), space O(1)
# Problem 2, max area
#   Pattern: two pointers converging, move the shorter line
#   Mistakes: right = len (IndexError); equal heights -> infinite loop;
#     area used the taller line; moved the taller pointer
#   Complexity: time O(n), space O(1)
