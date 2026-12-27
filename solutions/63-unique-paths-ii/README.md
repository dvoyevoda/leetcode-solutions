<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidW5pcXVlLXBhdGhzLWlpIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlVuaXF1ZSBQYXRocyBJSSIsImZyb250ZW5kSWQiOiI2MyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MjA1ODA5IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjdUMjE6MDY6MDAuNTk2WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyIG1zIiwibWVtb3J5IjoiMTkuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo3LjIxLCJtZW1vcnlQZXJjZW50aWxlIjo2LjgyLCJ0b3RhbFRlc3RzIjo0MywidGVzdHNQYXNzZWQiOjQzfX1dfQ== -->

# 63. Unique Paths II

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/unique-paths-ii/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/unique-paths-ii/submissions/2226205809/) | 2 ms (beats 7.21%) | 19.8 MB (beats 6.82%) | 43/43 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        @cache

        def dp(row, col):
                        
            if obstacleGrid[row][col] == 1:
                return 0
                
            if row + col == 0:
                return 1


            ways = 0

            if row > 0:
                ways += dp(row - 1, col)
            if col > 0:
                ways += dp(row, col - 1)

            return ways
        
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        return dp(m - 1, n - 1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
