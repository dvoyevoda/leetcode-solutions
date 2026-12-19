<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1jb3N0LXRvLWNvbm5lY3Qtc3RpY2tzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbmltdW0gQ29zdCB0byBDb25uZWN0IFN0aWNrcyIsImZyb250ZW5kSWQiOiIxMTY3IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA3NDUzMTYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQxODo0Mjo0Ny4wNzBaIiwic3RhdHMiOnsicnVudGltZSI6Ijc0IG1zIiwibWVtb3J5IjoiMjAuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1OS42OSwibWVtb3J5UGVyY2VudGlsZSI6NjUuODYsInRvdGFsVGVzdHMiOjI5LCJ0ZXN0c1Bhc3NlZCI6Mjl9fV19 -->

# 1167. Minimum Cost to Connect Sticks

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-cost-to-connect-sticks/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-cost-to-connect-sticks/submissions/2220745316/) | 74 ms (beats 59.69%) | 20.3 MB (beats 65.86%) | 29/29 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def connectSticks(self, sticks: list[int]) -> int:
        cost = 0
        heapq.heapify(sticks)

        while len(sticks) > 1:
            min1 = heapq.heappop(sticks)
            min2 = heapq.heappop(sticks)
            new_stick = (min1 + min2)

            cost += (new_stick)

            heapq.heappush(sticks, new_stick)

        return cost
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
