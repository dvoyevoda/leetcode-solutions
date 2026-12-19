<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoianVtcC1nYW1lLWlpaSIsInByb2JsZW0iOnsidGl0bGUiOiJKdW1wIEdhbWUgSUlJIiwiZnJvbnRlbmRJZCI6IjEzMDYiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDIyMDg4NCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDA1OjI1OjE4LjgxMFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjI4LjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjoxNy45NywidG90YWxUZXN0cyI6NTYsInRlc3RzUGFzc2VkIjo1Nn19XX0= -->

# 1306. Jump Game III

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/jump-game-iii/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/jump-game-iii/submissions/2220220884/) | 0 ms (beats 100%) | 28.2 MB (beats 17.97%) | 56/56 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        def neighbors(node):
            jumps = (node + arr[node], node - arr[node])

            for jump in jumps:
                if jump >= 0 and jump < len(arr) and jump not in seen:
                    seen.add(jump)
                    neighbors(jump)

        seen = {start}
        neighbors(start)
        for index in seen:
            if arr[index] == 0:
                return True
        return False
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
