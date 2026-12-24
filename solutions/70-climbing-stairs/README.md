<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY2xpbWJpbmctc3RhaXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkNsaW1iaW5nIFN0YWlycyIsImZyb250ZW5kSWQiOiI3MCIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNDI1MzEyMSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI0VDIyOjExOjA3Ljk1M1oiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjoyMy4yLCJ0b3RhbFRlc3RzIjo0NSwidGVzdHNQYXNzZWQiOjQ1fX1dfQ== -->

# 70. Climbing Stairs

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/climbing-stairs/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/climbing-stairs/submissions/2224253121/) | 0 ms (beats 100%) | 19.3 MB (beats 23.2%) | 45/45 | 2026-12-24 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def climbStairs(self, n: int) -> int:
        def dp(i):

            if i == 0 or i == 1:
                return 1

            if i in memo:
                return memo[i]
            
            ans = dp(i - 1) + dp(i - 2)
            memo[i] = ans
            return ans

        memo = {}
        return dp(n)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
