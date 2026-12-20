class Solution:
    def maxNumberOfApples(self, weight: list[int]) -> int:
        heapify(weight)
        total = 5000
        count = 0
        while total > 0 and weight:
            apple = heappop(weight)
            if apple <= total:
                total -= apple
                count += 1
        
        return count