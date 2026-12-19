<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoia3RoLWxhcmdlc3QtZWxlbWVudC1pbi1hLXN0cmVhbSIsInByb2JsZW0iOnsidGl0bGUiOiJLdGggTGFyZ2VzdCBFbGVtZW50IGluIGEgU3RyZWFtIiwiZnJvbnRlbmRJZCI6IjcwMyIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDc4NDg3NyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDIwOjM3OjE2LjIzNVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMzcgbXMiLCJtZW1vcnkiOiIyNS42IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjM3LjU5LCJtZW1vcnlQZXJjZW50aWxlIjozOS42MSwidG90YWxUZXN0cyI6MTIsInRlc3RzUGFzc2VkIjoxMn19XX0= -->

# 703. Kth Largest Element in a Stream

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/kth-largest-element-in-a-stream/submissions/2220784877/) | 37 ms (beats 37.59%) | 25.6 MB (beats 39.61%) | 12/12 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        heapq.heapify(nums)
        self.nums = nums

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)

        while len(self.nums) > self.k:
            heapq.heappop(self.nums)
        return self.nums[0]

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
