<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmVzdC10aW1lLXRvLWJ1eS1hbmQtc2VsbC1zdG9jay13aXRoLWNvb2xkb3duIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkJlc3QgVGltZSB0byBCdXkgYW5kIFNlbGwgU3RvY2sgd2l0aCBDb29sZG93biIsImZyb250ZW5kSWQiOiIzMDkiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjE5NTI4OSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI3VDIwOjI1OjUzLjAxN1oiLCJzdGF0cyI6eyJydW50aW1lIjoiOSBtcyIsIm1lbW9yeSI6IjI2IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjIwLjQzLCJtZW1vcnlQZXJjZW50aWxlIjo1LjcxLCJ0b3RhbFRlc3RzIjoyMTAsInRlc3RzUGFzc2VkIjoyMTB9fV19 -->

# 309. Best Time to Buy and Sell Stock with Cooldown

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/submissions/2226195289/) | 9 ms (beats 20.43%) | 26 MB (beats 5.71%) | 210/210 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        @cache

        def dp(i, holding):
            if i >= len(prices):
                return 0

            ans = dp(i + 1, holding)

            if holding:
                ans = max(ans, prices[i] + dp(i + 2, False))
            else:
                ans = max(ans, -prices[i] + dp(i + 1, True))
            
            return ans

        return dp(0, False)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
