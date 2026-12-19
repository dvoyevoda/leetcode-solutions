<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidG9wLWstZnJlcXVlbnQtZWxlbWVudHMiLCJwcm9ibGVtIjp7InRpdGxlIjoiVG9wIEsgRnJlcXVlbnQgRWxlbWVudHMiLCJmcm9udGVuZElkIjoiMzQ3IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA3NTE2OTYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQxODo1Njo1NC44MzVaIiwic3RhdHMiOnsicnVudGltZSI6IjQgbXMiLCJtZW1vcnkiOiIyMi44IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjc3LjM3LCJtZW1vcnlQZXJjZW50aWxlIjo1Mi42MywidG90YWxUZXN0cyI6MjYsInRlc3RzUGFzc2VkIjoyNn19XX0= -->

# 347. Top K Frequent Elements

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/top-k-frequent-elements/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/top-k-frequent-elements/submissions/2220751696/) | 4 ms (beats 77.37%) | 22.8 MB (beats 52.63%) | 26/26 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        heap = []
        
        for key, val in counts.items():
            heapq.heappush(heap, (val, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [pair[1] for pair in heap]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
