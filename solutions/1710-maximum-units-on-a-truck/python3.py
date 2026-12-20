class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        max_heap = []
        for box in boxTypes:
            boxes, units = box
            heapq.heappush(max_heap, (-units, boxes))

        total_units = 0

        while truckSize and max_heap:
            units, boxes = heapq.heappop(max_heap)
            take = min(boxes, truckSize)
            truckSize -= take
            total_units += take * -units
        
        return total_units