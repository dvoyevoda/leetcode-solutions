class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def check(divisor):
            ans = []
            for num in nums:
                ans.append(ceil(num / divisor))
            return sum(ans) <= threshold

        left, right = 1, max(nums)

        while left <= right:
            middle = (left + right) // 2

            if check(middle):
                right = middle - 1
            else:
                left = middle + 1
        return left