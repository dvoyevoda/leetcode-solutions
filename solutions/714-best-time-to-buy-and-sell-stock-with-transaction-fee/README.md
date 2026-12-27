<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmVzdC10aW1lLXRvLWJ1eS1hbmQtc2VsbC1zdG9jay13aXRoLXRyYW5zYWN0aW9uLWZlZSIsInByb2JsZW0iOnsidGl0bGUiOiJCZXN0IFRpbWUgdG8gQnV5IGFuZCBTZWxsIFN0b2NrIHdpdGggVHJhbnNhY3Rpb24gRmVlIiwiZnJvbnRlbmRJZCI6IjcxNCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MTkzNTM0IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjdUMjA6MTk6NDUuNzA1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI1NiBtcyIsIm1lbW9yeSI6IjI2LjEgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NjguMjcsIm1lbW9yeVBlcmNlbnRpbGUiOjY2LjE0LCJ0b3RhbFRlc3RzIjo0NSwidGVzdHNQYXNzZWQiOjQ1fX1dfQ== -->

# 714. Best Time to Buy and Sell Stock with Transaction Fee

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/submissions/2226193534/) | 56 ms (beats 68.27%) | 26.1 MB (beats 66.14%) | 45/45 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n = len(prices)
        
        max_holding, max_not_holding = -float("inf"), 0

        for i in range(n):

            max_holding = max(max_holding, max_not_holding - prices[i])
            max_not_holding = max(max_not_holding, max_holding + prices[i] - fee)
        

        return max(max_holding, max_not_holding)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
