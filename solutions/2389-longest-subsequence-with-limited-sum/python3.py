class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        ans = []

        prefix_sum = [nums[0]]

        for i in range(1, len(nums)):
            prefix_sum.append(nums[i] + prefix_sum[-1])

        for query in queries:
            count = 0
            for n in prefix_sum:
                if n <= query:
                    count += 1
            ans.append(count)
        return ans
