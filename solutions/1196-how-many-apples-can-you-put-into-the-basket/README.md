<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaG93LW1hbnktYXBwbGVzLWNhbi15b3UtcHV0LWludG8tdGhlLWJhc2tldCIsInByb2JsZW0iOnsidGl0bGUiOiJIb3cgTWFueSBBcHBsZXMgQ2FuIFlvdSBQdXQgaW50byB0aGUgQmFza2V0IiwiZnJvbnRlbmRJZCI6IjExOTYiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjEyOTQyODciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMFQxNTo1MDoyMy4zMThaIiwic3RhdHMiOnsicnVudGltZSI6IjEyIG1zIiwibWVtb3J5IjoiMTkuNCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1LjU2LCJtZW1vcnlQZXJjZW50aWxlIjo1LjkzLCJ0b3RhbFRlc3RzIjoxMjcsInRlc3RzUGFzc2VkIjoxMjd9fV19 -->

# 1196. How Many Apples Can You Put into the Basket

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/how-many-apples-can-you-put-into-the-basket/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/how-many-apples-can-you-put-into-the-basket/submissions/2221294287/) | 12 ms (beats 5.56%) | 19.4 MB (beats 5.93%) | 127/127 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxNumberOfApples(self, weight: list[int]) -> int:
        heapify(weight)
        total = 5000
        count = 0
        while total > 0 and weight:
            apple = heappop(weight)
            if apple <= total:
                total -= apple
                count += 1
        
        return count
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
