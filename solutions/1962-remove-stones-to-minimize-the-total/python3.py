class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        piles = [-x for x in piles]
        heapq.heapify(piles)

        for i in range(k):
            largest = heapq.heappop(piles)
            largest = floor(largest / 2)
            heapq.heappush(piles, largest)
        
        return -sum(piles)