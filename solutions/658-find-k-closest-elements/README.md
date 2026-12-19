<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC1rLWNsb3Nlc3QtZWxlbWVudHMiLCJwcm9ibGVtIjp7InRpdGxlIjoiRmluZCBLIENsb3Nlc3QgRWxlbWVudHMiLCJmcm9udGVuZElkIjoiNjU4IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA3NTY3NTUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQxOTowOTozMi4xOTlaIiwic3RhdHMiOnsicnVudGltZSI6Ijc3IG1zIiwibWVtb3J5IjoiMjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAuMDIsIm1lbW9yeVBlcmNlbnRpbGUiOjcuOTksInRvdGFsVGVzdHMiOjcwLCJ0ZXN0c1Bhc3NlZCI6NzB9fV19 -->

# 658. Find K Closest Elements

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-k-closest-elements/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-k-closest-elements/submissions/2220756755/) | 77 ms (beats 10.02%) | 22 MB (beats 7.99%) | 70/70 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap = []

        for num in arr:
            diff = abs(num - x)
            heapq.heappush(heap, (-diff, -num))

            if len(heap) > k:
                heapq.heappop(heap)
        
        return sorted([-pair[1] for pair in heap])
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
