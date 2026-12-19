class Solution:
    def connectSticks(self, sticks: list[int]) -> int:
        cost = 0
        heapq.heapify(sticks)

        while len(sticks) > 1:
            min1 = heapq.heappop(sticks)
            min2 = heapq.heappop(sticks)
            new_stick = (min1 + min2)

            cost += (new_stick)

            heapq.heappush(sticks, new_stick)

        return cost