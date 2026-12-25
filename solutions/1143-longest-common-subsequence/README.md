<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1jb21tb24tc3Vic2VxdWVuY2UiLCJwcm9ibGVtIjp7InRpdGxlIjoiTG9uZ2VzdCBDb21tb24gU3Vic2VxdWVuY2UiLCJmcm9udGVuZElkIjoiMTE0MyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI0ODAyNTEyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjVUMjA6NDE6MTcuNjU2WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxMzUyIG1zIiwibWVtb3J5IjoiMzE5LjQgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTcuOTgsIm1lbW9yeVBlcmNlbnRpbGUiOjcuMzEsInRvdGFsVGVzdHMiOjUxLCJ0ZXN0c1Bhc3NlZCI6NTF9fV19 -->

# 1143. Longest Common Subsequence

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-common-subsequence/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-common-subsequence/submissions/2224802512/) | 1352 ms (beats 17.98%) | 319.4 MB (beats 7.31%) | 51/51 | 2026-12-25 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        @cache
        def dp(i, j):
            if i < 0 or j < 0:
                return 0
            if text1[i] == text2[j]:
                return 1 + dp(i - 1, j - 1)
            if text1[i] != text2[j]:
                return max(dp(i - 1, j), dp(i, j - 1))
        
        return dp(len(text1)-1,len(text2)-1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
