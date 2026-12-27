class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        
        hold, sold, cooldown = -float("inf"), 0, 0

        for i in range(n):

            hold = max(hold, cooldown - prices[i])
            cooldown = max(cooldown, sold)      
            sold = hold + prices[i]

        return max(sold, cooldown)