<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY29pbi1jaGFuZ2UiLCJwcm9ibGVtIjp7InRpdGxlIjoiQ29pbiBDaGFuZ2UiLCJmcm9udGVuZElkIjoiMzIyIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjQyNjA1NzkiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yNFQyMjo1NzowOS4zODdaIiwic3RhdHMiOnsicnVudGltZSI6IjQ2MCBtcyIsIm1lbW9yeSI6IjE5LjUgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NzMuNTMsIm1lbW9yeVBlcmNlbnRpbGUiOjY4LjQsInRvdGFsVGVzdHMiOjE5MSwidGVzdHNQYXNzZWQiOjE5MX19XX0= -->

# 322. Coin Change

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/coin-change/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/coin-change/submissions/2224260579/) | 460 ms (beats 73.53%) | 19.5 MB (beats 68.4%) | 191/191 | 2026-12-24 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        dp = [float('inf')] * (amount + 1)

        dp[0] = 0

        for i in range(amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], 1 + dp[i - coin])

        return dp[amount] if dp[amount] != float('inf') else -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
