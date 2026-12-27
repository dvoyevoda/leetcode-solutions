<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1wYXRoLXN1bSIsInByb2JsZW0iOnsidGl0bGUiOiJNaW5pbXVtIFBhdGggU3VtIiwiZnJvbnRlbmRJZCI6IjY0IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjYyMDMzMDgiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yN1QyMDo1NTo0Ny4xMjJaIiwic3RhdHMiOnsicnVudGltZSI6IjU3IG1zIiwibWVtb3J5IjoiMzIuNiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4Ljk3LCJtZW1vcnlQZXJjZW50aWxlIjo1LjcsInRvdGFsVGVzdHMiOjY2LCJ0ZXN0c1Bhc3NlZCI6NjZ9fV19 -->

# 64. Minimum Path Sum

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-path-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-path-sum/submissions/2226203308/) | 57 ms (beats 8.97%) | 32.6 MB (beats 5.7%) | 66/66 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        @cache
        def dp(row, col):
            if row + col == 0:
                return grid[0][0]

            ans = float("inf")

            if row > 0:
                ans = min(ans, dp(row - 1, col))
            if col > 0:
                ans = min(ans, dp(row, col - 1))


            return grid[row][col] + ans

        return dp(m - 1, n - 1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
