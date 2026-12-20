class Solution:
    def partitionArray(self, nums: list[int], k: int) -> int:
        nums.sort()
        count = 1

        curr_min = nums[0]
        curr_max = nums[0]
        for num in nums:
            curr_max = max(curr_max, num)

            if curr_max - curr_min > k:
                count += 1
                curr_min = num
        return count