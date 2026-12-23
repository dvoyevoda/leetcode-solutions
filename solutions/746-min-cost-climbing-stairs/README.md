<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluLWNvc3QtY2xpbWJpbmctc3RhaXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbiBDb3N0IENsaW1iaW5nIFN0YWlycyIsImZyb250ZW5kSWQiOiI3NDYiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjM1NTgwNDgiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yM1QxOToyNTo1OC4yMDhaIiwic3RhdHMiOnsicnVudGltZSI6IjEyIG1zIiwibWVtb3J5IjoiMjEuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1LjY2LCJtZW1vcnlQZXJjZW50aWxlIjo2LjUzLCJ0b3RhbFRlc3RzIjoyODYsInRlc3RzUGFzc2VkIjoyODZ9fV19 -->

# 746. Min Cost Climbing Stairs

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/min-cost-climbing-stairs/submissions/2223558048/) | 12 ms (beats 5.66%) | 21.8 MB (beats 6.53%) | 286/286 | 2026-12-23 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        def dp(i):
            if i == 0 or i == 1:
                return 0
            
            if i in memo:
                return memo[i]

            memo[i] =  min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2])
            return memo[i]
        memo = {}
        return dp(len(cost))
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
