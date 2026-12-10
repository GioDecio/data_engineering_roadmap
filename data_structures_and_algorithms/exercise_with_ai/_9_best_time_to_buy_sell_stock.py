# You are given an array prices where prices[i] is the price of a given stock on the ith day.
# You want to maximize your profit by choosing a single day to buy one stock
# and choosing a different day in the future to sell that stock.
# Return the maximum profit you can achieve from this transaction.
# If you cannot achieve any profit, return 0.

# Example 1
# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6 - 1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed: you must buy before you sell.

# Example 2
# Input: prices = [7,6,4,3,1]
# Output: 0
# Explanation: No transaction is done, i.e. max profit = 0.

# Constraints:

# 1 <= prices.length <= 10^5
# 0 <= prices[i] <= 10^4


def max_profit(prices: list[int]) -> int:
    lowest_fare = prices[0]
    max_profit = 0
    for price in prices:
        lowest_fare = min(lowest_fare, price)
        profit = price - lowest_fare
        max_profit = max(profit, max_profit)

    return max_profit


def max_profit_see_window(prices: list[int]) -> int:
    left, right, max_profit = 0, 1, 0
    while right < len(prices):
        if prices[left] > prices[right]:
            left = right
        else:
            max_profit = max(max_profit, prices[right] - prices[left])
        right += 1

    return max_profit


# Log (2026-12-10)
# Pattern: sliding window (left = buy day, right = sell day, same direction, one pass)
# Mistakes: left += 1 instead of left = right when a new lowest price appears
# Complexity: time O(n), space O(1)
