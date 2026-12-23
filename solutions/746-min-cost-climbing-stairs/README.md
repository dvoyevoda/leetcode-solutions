<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluLWNvc3QtY2xpbWJpbmctc3RhaXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbiBDb3N0IENsaW1iaW5nIFN0YWlycyIsImZyb250ZW5kSWQiOiI3NDYiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjM1NjIyNjUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yM1QxOTozNzoxMC42ODRaIiwic3RhdHMiOnsicnVudGltZSI6IjMgbXMiLCJtZW1vcnkiOiIxOS4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjQyLjk3LCJtZW1vcnlQZXJjZW50aWxlIjo3Mi4xMSwidG90YWxUZXN0cyI6Mjg2LCJ0ZXN0c1Bhc3NlZCI6Mjg2fX1dfQ== -->

# 746. Min Cost Climbing Stairs

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/min-cost-climbing-stairs/submissions/2223562265/) | 3 ms (beats 42.97%) | 19.2 MB (beats 72.11%) | 286/286 | 2026-12-23 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)

        dp = [0] * (n + 1)

        for i in range(2, n + 1):
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])

        return dp[n]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
