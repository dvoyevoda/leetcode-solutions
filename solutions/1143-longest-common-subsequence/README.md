<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1jb21tb24tc3Vic2VxdWVuY2UiLCJwcm9ibGVtIjp7InRpdGxlIjoiTG9uZ2VzdCBDb21tb24gU3Vic2VxdWVuY2UiLCJmcm9udGVuZElkIjoiMTE0MyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI0NzkxMzc4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjVUMTk6NTg6NTYuNjEyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyMTA1IG1zIiwibWVtb3J5IjoiNDUyLjggTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NS45MywibWVtb3J5UGVyY2VudGlsZSI6NS41OCwidG90YWxUZXN0cyI6NTEsInRlc3RzUGFzc2VkIjo1MX19XX0= -->

# 1143. Longest Common Subsequence

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-common-subsequence/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-common-subsequence/submissions/2224791378/) | 2105 ms (beats 5.93%) | 452.8 MB (beats 5.58%) | 51/51 | 2026-12-25 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        @cache
        def dp(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if text1[i] == text2[j]:
                return 1 + dp(i + 1, j + 1)
            if text1[i] != text2[j]:
                return max(dp(i + 1, j), dp(i, j + 1))
        
        return dp(0,0)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
