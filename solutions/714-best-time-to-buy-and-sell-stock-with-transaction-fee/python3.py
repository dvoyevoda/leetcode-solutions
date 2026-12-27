class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n = len(prices)
        
        max_holding, max_not_holding = -float("inf"), 0

        for i in range(n):

            max_holding = max(max_holding, max_not_holding - prices[i])
            max_not_holding = max(max_not_holding, max_holding + prices[i] - fee)
        

        return max(max_holding, max_not_holding)