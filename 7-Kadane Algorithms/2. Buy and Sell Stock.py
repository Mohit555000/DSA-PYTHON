# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/
# Time complexity: O(n) - traverse the prices once.
# Auxiliary space complexity: O(1) - use a constant number of variables.


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        best_if_sell_today = 0  # nothing before day 0
        best_profit = 0

        for i in range(1, len(prices)):
            daily_change = prices[i] - prices[i - 1]
            best_if_sell_today = max(daily_change, best_if_sell_today + daily_change)
            best_profit = max(best_profit, best_if_sell_today)

        return best_profit
