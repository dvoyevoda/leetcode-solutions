<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaG91c2Utcm9iYmVyIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkhvdXNlIFJvYmJlciIsImZyb250ZW5kSWQiOiIxOTgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMzU3ODM3MSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIzVDIwOjI2OjI3LjExNVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjYgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjo2LjY3LCJ0b3RhbFRlc3RzIjo3MCwidGVzdHNQYXNzZWQiOjcwfX1dfQ== -->

# 198. House Robber

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/house-robber/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/house-robber/submissions/2223578371/) | 0 ms (beats 100%) | 19.6 MB (beats 6.67%) | 70/70 | 2026-12-23 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        @cache
        def dp(i):

            if i == 0:
                return nums[0]
            if i == 1:
                return max(nums[0], nums[1])

            return max(dp(i-1), dp(i-2) + nums[i])

        return dp(len(nums) - 1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
