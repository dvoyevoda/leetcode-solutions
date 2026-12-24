class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        @cache

        def dp(i):

            if i == n or i == n + 1:
                return 0

            return min(dp(i+1), dp(i+2)) + cost[i]

        return min(dp(0), dp(1))