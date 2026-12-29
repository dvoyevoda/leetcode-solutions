class Solution:
    def maximumProduct(self, nums: list[int], k: int) -> int:
        heapify(nums)
        ans = 1

        for _ in range(k):
            num = heappop(nums)
            num += 1
            heappush(nums, num)

        for num in nums:
            ans = ans * num % (10**9 + 7)
        return ans 