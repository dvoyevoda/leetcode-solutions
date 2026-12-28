class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        furthest = 0

        for trip in trips:
            furthest = max(furthest, trip[2])

        timeline = [0] * (furthest + 1)

        for trip in trips:
            passengers = trip[0]

            timeline[trip[1]] += passengers
            timeline[trip[2]] -= passengers

        occupancy = 0
        for point in timeline:
            occupancy += point
            if occupancy > capacity:
                return False
        return True