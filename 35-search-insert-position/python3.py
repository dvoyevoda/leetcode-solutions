class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2

            if nums[middle] == target:
                return middle

            if target < nums[middle]:
                right = middle - 1
            if nums[middle] < target:
                left = middle + 1
        return left
        

            

