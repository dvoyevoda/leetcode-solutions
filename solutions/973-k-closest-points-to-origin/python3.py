class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        pointsWithDistance = []
        ans = []

        for point in points:
            x1, y1 = point
            distance = sqrt((x1 - 0)**2 + (y1 - 0)**2)
            heapq.heappush(pointsWithDistance, (distance, point))
        
        for _ in range(k):
            ans.append(heapq.heappop(pointsWithDistance)[1])
        
        return ans
