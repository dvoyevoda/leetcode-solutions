class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # 1 2 6 24      prefix 
        # 24 24 12 4    suffix

        # 1 2 3 4       nums
        # 24 12 8 6     ans

        """
        prefix 
        1
        1 x 2
        1 x 2 x 3
        1 x 2 x 3 x 4

        suffix
        1 x 2 x 3 x 4      
        1 x 2 x 3
        1 x 2
        1

        ans
        2 x 3 x 4
        1 x 3 x 4
        1 x 2 x 4
        1 x 2 x 3
        """
        answer = [1] * len(nums)
        suffix = 1

        for i in range(len(nums) - 1):
            answer[i + 1] = nums[i] * answer[i]

        for i in range(len(nums)-1, 0, -1):
            suffix *= nums[i]
            answer[i - 1] = suffix * answer[i - 1]
        return answer