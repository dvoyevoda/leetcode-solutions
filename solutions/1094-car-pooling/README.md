<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY2FyLXBvb2xpbmciLCJwcm9ibGVtIjp7InRpdGxlIjoiQ2FyIFBvb2xpbmciLCJmcm9udGVuZElkIjoiMTA5NCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MjQ0MDExIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjhUMDA6MzE6MTEuNjI5WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjc3LjE3LCJ0b3RhbFRlc3RzIjo2MiwidGVzdHNQYXNzZWQiOjYyfX1dfQ== -->

# 1094. Car Pooling

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/car-pooling/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/car-pooling/submissions/2226244011/) | 0 ms (beats 100%) | 19.5 MB (beats 77.17%) | 62/62 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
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
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
