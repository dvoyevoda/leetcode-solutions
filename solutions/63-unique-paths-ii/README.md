<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidW5pcXVlLXBhdGhzLWlpIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlVuaXF1ZSBQYXRocyBJSSIsImZyb250ZW5kSWQiOiI2MyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MjA3MjE4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjdUMjE6MTI6MDMuNjAyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjU3LjA1LCJ0b3RhbFRlc3RzIjo0MywidGVzdHNQYXNzZWQiOjQzfX1dfQ== -->

# 63. Unique Paths II

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/unique-paths-ii/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/unique-paths-ii/submissions/2226207218/) | 0 ms (beats 100%) | 19.3 MB (beats 57.05%) | 43/43 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        
        dp = [[0] * n for _ in range(m)]

        dp[0][0] = 1 - obstacleGrid[0][0]

        for row in range(m):
            for col in range(n):
                if obstacleGrid[row][col] == 1:
                    continue
                if row > 0:
                    dp[row][col] += dp[row - 1][col]
                if col > 0:
                    dp[row][col] += dp[row][col - 1]
                
        return dp[m - 1][n - 1]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
