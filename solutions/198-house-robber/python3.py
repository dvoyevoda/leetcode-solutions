class Solution:
    def rob(self, nums: list[int]) -> int:
        
        dp = [0] * (len(nums) + 2)

        for i in range(len(nums)):

            if i == 0:
                dp[i] = nums[0]
            if i == 1:
                dp[i] = max(nums[0], nums[1])

            dp[i] = max(dp[i-1], dp[i-2] + nums[i])

        return dp[len(nums) - 1]