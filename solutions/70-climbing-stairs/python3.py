class Solution:
    def climbStairs(self, n: int) -> int:
        def dp(i):

            if i == 0 or i == 1:
                return 1

            if i in memo:
                return memo[i]
            
            ans = dp(i - 1) + dp(i - 2)
            memo[i] = ans
            return ans

        memo = {}
        return dp(n)