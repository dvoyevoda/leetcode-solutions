<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaXBvIiwicHJvYmxlbSI6eyJ0aXRsZSI6IklQTyIsImZyb250ZW5kSWQiOiI1MDIiLCJkaWZmaWN1bHR5IjoiSGFyZCIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA4NzYxNDAiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMFQwMjo1NjoxOS4wNzNaIiwic3RhdHMiOnsicnVudGltZSI6IjUwNiBtcyIsIm1lbW9yeSI6IjQ2LjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAuMTMsIm1lbW9yeVBlcmNlbnRpbGUiOjUxLjk4LCJ0b3RhbFRlc3RzIjo0MCwidGVzdHNQYXNzZWQiOjQwfX1dfQ== -->

# 502. IPO

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/ipo/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/ipo/submissions/2220876140/) | 506 ms (beats 10.13%) | 46.2 MB (beats 51.98%) | 40/40 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        # min heap (capital, profit)
        # max heap (profit, capital)

        min_heap = []
        max_heap = []
        n = len(profits)
        total_profit = 0

        for i in range(n):
            heapq.heappush(min_heap, (capital[i], profits[i]))

        for _ in range(k):
            while min_heap:
                capital, profit = min_heap[0]
                if capital <= w:
                    capital, profit = heapq.heappop(min_heap)
                    heapq.heappush(max_heap, (-profit, capital))
                else:
                    break
            if max_heap:
                profit, capital = heapq.heappop(max_heap)
                w -= profit
        
        return w

        

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
