<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4aW11bS11bml0cy1vbi1hLXRydWNrIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1heGltdW0gVW5pdHMgb24gYSBUcnVjayIsImZyb250ZW5kSWQiOiIxNzEwIiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxMjg2NTI2IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMTU6Mzc6NDQuODcyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxMSBtcyIsIm1lbW9yeSI6IjE5LjcgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTcuODUsIm1lbW9yeVBlcmNlbnRpbGUiOjUuOTUsInRvdGFsVGVzdHMiOjc3LCJ0ZXN0c1Bhc3NlZCI6Nzd9fV19 -->

# 1710. Maximum Units on a Truck

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/maximum-units-on-a-truck/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/maximum-units-on-a-truck/submissions/2221286526/) | 11 ms (beats 17.85%) | 19.7 MB (beats 5.95%) | 77/77 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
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
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
