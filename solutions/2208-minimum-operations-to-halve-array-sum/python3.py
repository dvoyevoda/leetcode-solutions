class Solution:
    def halveArray(self, nums: list[int]) -> int:
        currSum = sum(nums)
        halfSum = currSum / 2
        operations = 0

        nums = [-n for n in nums]
        heapq.heapify(nums)


        while currSum > halfSum:
            largest = heapq.heappop(nums)
            largest /= 2
            currSum -= abs(largest)
            operations += 1
            heapq.heappush(nums, largest)
        
        return operations

