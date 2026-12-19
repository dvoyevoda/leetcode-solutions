<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibGFzdC1zdG9uZS13ZWlnaHQiLCJwcm9ibGVtIjp7InRpdGxlIjoiTGFzdCBTdG9uZSBXZWlnaHQiLCJmcm9udGVuZElkIjoiMTA0NiIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDcyMTQyNiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDE4OjAzOjA0LjEwMloiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjo0NC4zOSwidG90YWxUZXN0cyI6NzQsInRlc3RzUGFzc2VkIjo3NH19XX0= -->

# 1046. Last Stone Weight

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/last-stone-weight/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/last-stone-weight/submissions/2220721426/) | 0 ms (beats 100%) | 19.3 MB (beats 44.39%) | 74/74 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)

            if stone1 != stone2:
                new_stone = stone1 - stone2
                heapq.heappush(stones, new_stone)
        
        return (abs(stones[0]) if stones else 0)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
