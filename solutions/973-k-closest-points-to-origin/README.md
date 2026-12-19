<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiay1jbG9zZXN0LXBvaW50cy10by1vcmlnaW4iLCJwcm9ibGVtIjp7InRpdGxlIjoiSyBDbG9zZXN0IFBvaW50cyB0byBPcmlnaW4iLCJmcm9udGVuZElkIjoiOTczIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA3ODE1NzEiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQyMDoyNDowNy43NzVaIiwic3RhdHMiOnsicnVudGltZSI6IjgzIG1zIiwibWVtb3J5IjoiMjQuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxOC4wNSwibWVtb3J5UGVyY2VudGlsZSI6NTUuMDcsInRvdGFsVGVzdHMiOjg3LCJ0ZXN0c1Bhc3NlZCI6ODd9fV19 -->

# 973. K Closest Points to Origin

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/k-closest-points-to-origin/submissions/2220781571/) | 83 ms (beats 18.05%) | 24.8 MB (beats 55.07%) | 87/87 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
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
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
