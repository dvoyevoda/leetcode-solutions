<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmVtb3ZlLXN0b25lcy10by1taW5pbWl6ZS10aGUtdG90YWwiLCJwcm9ibGVtIjp7InRpdGxlIjoiUmVtb3ZlIFN0b25lcyB0byBNaW5pbWl6ZSB0aGUgVG90YWwiLCJmcm9udGVuZElkIjoiMTk2MiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwNzQyMjA1IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTlUMTg6MzY6MjMuMzczWiIsInN0YXRzIjp7InJ1bnRpbWUiOiI1MjYgbXMiLCJtZW1vcnkiOiIzNC4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjg2LjI5LCJtZW1vcnlQZXJjZW50aWxlIjoxMi43MiwidG90YWxUZXN0cyI6NjAsInRlc3RzUGFzc2VkIjo2MH19XX0= -->

# 1962. Remove Stones to Minimize the Total

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/remove-stones-to-minimize-the-total/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/remove-stones-to-minimize-the-total/submissions/2220742205/) | 526 ms (beats 86.29%) | 34.1 MB (beats 12.72%) | 60/60 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        piles = [-x for x in piles]
        heapq.heapify(piles)

        for i in range(k):
            largest = heapq.heappop(piles)
            largest = floor(largest / 2)
            heapq.heappush(piles, largest)
        
        return -sum(piles)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
