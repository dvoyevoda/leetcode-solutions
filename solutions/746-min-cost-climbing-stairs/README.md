<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluLWNvc3QtY2xpbWJpbmctc3RhaXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbiBDb3N0IENsaW1iaW5nIFN0YWlycyIsImZyb250ZW5kSWQiOiI3NDYiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjQyNTY5MjkiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yNFQyMjozMzo0MS4yOTRaIiwic3RhdHMiOnsicnVudGltZSI6IjExIG1zIiwibWVtb3J5IjoiMjMuMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMC40LCJtZW1vcnlQZXJjZW50aWxlIjo2LjUzLCJ0b3RhbFRlc3RzIjoyODYsInRlc3RzUGFzc2VkIjoyODZ9fV19 -->

# 746. Min Cost Climbing Stairs

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/min-cost-climbing-stairs/submissions/2224256929/) | 11 ms (beats 10.4%) | 23.2 MB (beats 6.53%) | 286/286 | 2026-12-24 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        @cache

        def dp(i):

            if i == n or i == n + 1:
                return 0

            return min(dp(i+1), dp(i+2)) + cost[i]

        return min(dp(0), dp(1))
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
