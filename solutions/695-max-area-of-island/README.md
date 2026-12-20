<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4LWFyZWEtb2YtaXNsYW5kIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1heCBBcmVhIG9mIElzbGFuZCIsImZyb250ZW5kSWQiOiI2OTUiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDExMDgyNSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE4VDIzOjEyOjA4LjgzOFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMzAgbXMiLCJtZW1vcnkiOiIyNC4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjE5LjM2LCJtZW1vcnlQZXJjZW50aWxlIjo1LjA1LCJ0b3RhbFRlc3RzIjo3MjgsInRlc3RzUGFzc2VkIjo3Mjh9fV19 -->

# 695. Max Area of Island

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/max-area-of-island/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/max-area-of-island/submissions/2220110825/) | 30 ms (beats 19.36%) | 24.1 MB (beats 5.05%) | 728/728 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        def valid(row, col):
            return 0 <= row < m and 0 <= col < n and grid[row][col] == 1
        
        def dfs(row, col):
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    dfs(next_row, next_col)

        maximum = 0
        seen_offset = 0
        seen = set()
        m = len(grid)
        n = len(grid[0])
        directions = [(0,1),(1,0),(0,-1),(-1,0)]

        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1 and (row, col) not in seen:
                    seen_offset = len(seen)
                    seen.add((row, col))
                    dfs(row, col)
                    maximum = max(maximum, len(seen) - seen_offset)
        
        return maximum
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
