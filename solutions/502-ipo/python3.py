class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        # min heap (capital, profit)
        # max heap (profit, capital)

        min_heap = []
        max_heap = []
        n = len(profits)
        total_profit = 0

        for i in range(n):
            heapq.heappush(min_heap, (capital[i], profits[i]))

        for _ in range(k):
            while min_heap:
                capital, profit = min_heap[0]
                if capital <= w:
                    capital, profit = heapq.heappop(min_heap)
                    heapq.heappush(max_heap, (-profit, capital))
                else:
                    break
            if max_heap:
                profit, capital = heapq.heappop(max_heap)
                w -= profit
        
        return w

        

