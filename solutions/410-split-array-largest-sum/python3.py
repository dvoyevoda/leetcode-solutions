class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def check(threshold):
            running_sum = 0
            parts = 1
            for num in nums:
                running_sum += num
                if running_sum > threshold:
                    parts += 1
                    running_sum = num
            return parts <= k

        
        left, right = max(nums), sum(nums)

        while left <= right:
            middle = (left + right) // 2

            if check(middle):
                right = middle - 1
            else:
                left = middle + 1
        
        return left