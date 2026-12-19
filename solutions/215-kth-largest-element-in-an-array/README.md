<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoia3RoLWxhcmdlc3QtZWxlbWVudC1pbi1hbi1hcnJheSIsInByb2JsZW0iOnsidGl0bGUiOiJLdGggTGFyZ2VzdCBFbGVtZW50IGluIGFuIEFycmF5IiwiZnJvbnRlbmRJZCI6IjIxNSIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwNzc5ODM0IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTlUMjA6MTg6MDEuNjM0WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxMDkgbXMiLCJtZW1vcnkiOiIzMS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjI3LjYzLCJtZW1vcnlQZXJjZW50aWxlIjoyMi4wOSwidG90YWxUZXN0cyI6NDcsInRlc3RzUGFzc2VkIjo0N319XX0= -->

# 215. Kth Largest Element in an Array

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/kth-largest-element-in-an-array/submissions/2220779834/) | 109 ms (beats 27.63%) | 31.3 MB (beats 22.09%) | 47/47 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        nums = [-num for num in nums]
        heapq.heapify(nums)

        for _ in range(k-1): 
            heapq.heappop(nums)
        
        return -nums[0]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
