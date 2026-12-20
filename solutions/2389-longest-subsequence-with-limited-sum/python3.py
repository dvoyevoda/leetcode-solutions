class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        ans = []

        prefix_sum = [nums[0]]

        for i in range(1, len(nums)):
            prefix_sum.append(nums[i] + prefix_sum[-1])

        for query in queries:
            left, right = 0, len(prefix_sum) - 1

            while left <= right:
                middle = (left + right) // 2
                if prefix_sum[middle] <= query:
                    left = middle + 1
                else:
                    right = middle - 1
            ans.append(left)
        return ans
