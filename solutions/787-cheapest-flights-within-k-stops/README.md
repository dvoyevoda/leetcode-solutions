<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY2hlYXBlc3QtZmxpZ2h0cy13aXRoaW4tay1zdG9wcyIsInByb2JsZW0iOnsidGl0bGUiOiJDaGVhcGVzdCBGbGlnaHRzIFdpdGhpbiBLIFN0b3BzIiwiZnJvbnRlbmRJZCI6Ijc4NyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI3NjcyOTk4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjlUMTg6NTg6MjYuMjU2WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI1IG1zIiwibWVtb3J5IjoiMjEgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NzMuMywibWVtb3J5UGVyY2VudGlsZSI6MzAuMTgsInRvdGFsVGVzdHMiOjU5LCJ0ZXN0c1Bhc3NlZCI6NTl9fV19 -->

# 787. Cheapest Flights Within K Stops

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/cheapest-flights-within-k-stops/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/cheapest-flights-within-k-stops/submissions/2227672998/) | 5 ms (beats 73.3%) | 21 MB (beats 30.18%) | 59/59 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for x, y, z in flights:
            graph[x].append([y, z])

        stops = [inf] * n
        heap = [(0, src, 0)] # distance, node

        while heap:
            curr_dist, node, stop_count = heappop(heap)
            if node == dst:
                return curr_dist
            if stop_count >= stops[node] or stop_count > k:
                continue

            stops[node] = stop_count
            for neighbor, weight in graph[node]:
                heappush(heap, (curr_dist + weight, neighbor, stop_count + 1))
        
        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
