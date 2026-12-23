<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaG91c2Utcm9iYmVyIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkhvdXNlIFJvYmJlciIsImZyb250ZW5kSWQiOiIxOTgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMzU4MDI5NyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIzVDIwOjMyOjQ4LjkzMVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjEgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjo1OS41NiwidG90YWxUZXN0cyI6NzAsInRlc3RzUGFzc2VkIjo3MH19XX0= -->

# 198. House Robber

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/house-robber/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/house-robber/submissions/2223580297/) | 0 ms (beats 100%) | 19.1 MB (beats 59.56%) | 70/70 | 2026-12-23 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        
        dp = [0] * (len(nums) + 2)

        for i in range(len(nums)):

            if i == 0:
                dp[i] = nums[0]
            if i == 1:
                dp[i] = max(nums[0], nums[1])

            dp[i] = max(dp[i-1], dp[i-2] + nums[i])

        return dp[len(nums) - 1]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
