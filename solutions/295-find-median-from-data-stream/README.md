<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC1tZWRpYW4tZnJvbS1kYXRhLXN0cmVhbSIsInByb2JsZW0iOnsidGl0bGUiOiJGaW5kIE1lZGlhbiBmcm9tIERhdGEgU3RyZWFtIiwiZnJvbnRlbmRJZCI6IjI5NSIsImRpZmZpY3VsdHkiOiJIYXJkIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDczOTQ0OCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDE4OjMxOjA5Ljg3OVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMzYxIG1zIiwibWVtb3J5IjoiNDEuNiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjozOC4yNywibWVtb3J5UGVyY2VudGlsZSI6ODMuNzUsInRvdGFsVGVzdHMiOjIyLCJ0ZXN0c1Bhc3NlZCI6MjJ9fV19 -->

# 295. Find Median from Data Stream

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-median-from-data-stream/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-median-from-data-stream/submissions/2220739448/) | 361 ms (beats 38.27%) | 41.6 MB (beats 83.75%) | 22/22 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.max_heap, -num)
        heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        if len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (self.min_heap[0] - self.max_heap[0]) / 2

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
