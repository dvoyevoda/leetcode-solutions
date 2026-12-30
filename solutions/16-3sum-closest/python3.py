class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        ans = -inf
        nums.sort()
        n = len(nums)

        for i in range(n):
            
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, n - 1

            while left < right:
                curr = nums[left] + nums[right] + nums[i]

                if curr < target:
                    left += 1
                elif curr > target:
                    right -= 1   
                else:
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                
                if abs(curr - target) < abs(ans - target):
                    ans = curr

        return ans      