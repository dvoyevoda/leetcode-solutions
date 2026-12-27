<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmVzdC10aW1lLXRvLWJ1eS1hbmQtc2VsbC1zdG9jay13aXRoLWNvb2xkb3duIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkJlc3QgVGltZSB0byBCdXkgYW5kIFNlbGwgU3RvY2sgd2l0aCBDb29sZG93biIsImZyb250ZW5kSWQiOiIzMDkiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjE5NzI5MyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI3VDIwOjMyOjUxLjQ4NVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMSBtcyIsIm1lbW9yeSI6IjE5LjQgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NzIuMjQsIm1lbW9yeVBlcmNlbnRpbGUiOjY4LjI5LCJ0b3RhbFRlc3RzIjoyMTAsInRlc3RzUGFzc2VkIjoyMTB9fV19 -->

# 309. Best Time to Buy and Sell Stock with Cooldown

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/submissions/2226197293/) | 1 ms (beats 72.24%) | 19.4 MB (beats 68.29%) | 210/210 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        
        hold, sold, cooldown = -float("inf"), 0, 0

        for i in range(n):

            hold = max(hold, cooldown - prices[i])
            cooldown = max(cooldown, sold)      
            sold = hold + prices[i]

        return max(sold, cooldown)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
