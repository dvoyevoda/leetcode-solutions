<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1jb21tb24tc3Vic2VxdWVuY2UiLCJwcm9ibGVtIjp7InRpdGxlIjoiTG9uZ2VzdCBDb21tb24gU3Vic2VxdWVuY2UiLCJmcm9udGVuZElkIjoiMTE0MyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI0ODE2NzE5IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjVUMjE6NDk6NDkuNTg1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI0MjMgbXMiLCJtZW1vcnkiOiI0NC40IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjU2LjQyLCJtZW1vcnlQZXJjZW50aWxlIjo1MC41MiwidG90YWxUZXN0cyI6NTEsInRlc3RzUGFzc2VkIjo1MX19XX0= -->

# 1143. Longest Common Subsequence

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-common-subsequence/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-common-subsequence/submissions/2224816719/) | 423 ms (beats 56.42%) | 44.4 MB (beats 50.52%) | 51/51 | 2026-12-25 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        m = len(text1) # row
        n = len(text2) # col

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m - 1, -1, -1): # row text1
            for j in range(n - 1, -1, -1): # col text2
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
        
        return dp[0][0]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
