class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)

            if stone1 != stone2:
                new_stone = stone1 - stone2
                heapq.heappush(stones, new_stone)
        
        return (abs(stones[0]) if stones else 0)