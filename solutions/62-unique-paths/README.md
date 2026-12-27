<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidW5pcXVlLXBhdGhzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlVuaXF1ZSBQYXRocyIsImZyb250ZW5kSWQiOiI2MiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MjAwNjk2IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjdUMjA6NDU6MTkuMDg1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjAuMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjozNi40NSwibWVtb3J5UGVyY2VudGlsZSI6NS44MSwidG90YWxUZXN0cyI6NzAsInRlc3RzUGFzc2VkIjo3MH19XX0= -->

# 62. Unique Paths

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/unique-paths/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/unique-paths/submissions/2226200696/) | 1 ms (beats 36.45%) | 20.2 MB (beats 5.81%) | 70/70 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def dp(row, col):

            if row == 0 and col == 0:
                return 1
            ways = 0
            if row > 0:
                ways += dp(row - 1, col)
            if col > 0:
                ways += dp(row, col - 1)

            return ways 

        
        return dp(m - 1, n - 1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
