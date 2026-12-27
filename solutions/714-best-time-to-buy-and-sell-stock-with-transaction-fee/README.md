<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmVzdC10aW1lLXRvLWJ1eS1hbmQtc2VsbC1zdG9jay13aXRoLXRyYW5zYWN0aW9uLWZlZSIsInByb2JsZW0iOnsidGl0bGUiOiJCZXN0IFRpbWUgdG8gQnV5IGFuZCBTZWxsIFN0b2NrIHdpdGggVHJhbnNhY3Rpb24gRmVlIiwiZnJvbnRlbmRJZCI6IjcxNCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MTg3Mjg2IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjdUMTk6NTk6MzMuOTE4WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI4MDAgbXMiLCJtZW1vcnkiOiIyNzQuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMi45NCwibWVtb3J5UGVyY2VudGlsZSI6NS4zMSwidG90YWxUZXN0cyI6NDUsInRlc3RzUGFzc2VkIjo0NX19XX0= -->

# 714. Best Time to Buy and Sell Stock with Transaction Fee

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/submissions/2226187286/) | 800 ms (beats 12.94%) | 274.8 MB (beats 5.31%) | 45/45 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        @cache
        def dp(i, holding):

            if i == len(prices):
                return 0

            ans = dp(i + 1, holding)

            if holding:
                ans = max(ans, prices[i] + dp(i + 1, False) - fee)
            else:
                ans = max(ans, -prices[i] + dp(i + 1, True))
            
            return ans

        return dp(0, False)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
