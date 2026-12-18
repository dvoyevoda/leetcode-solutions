<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibnVtYmVyLW9mLWlzbGFuZHMiLCJwcm9ibGVtIjp7InRpdGxlIjoiTnVtYmVyIG9mIElzbGFuZHMiLCJmcm9udGVuZElkIjoiMjAwIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTk1NDI0MzkiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQwNDoyOTozNC43OTZaIiwic3RhdHMiOnsicnVudGltZSI6IjI2NyBtcyIsIm1lbW9yeSI6IjMxLjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MjYuMDEsIm1lbW9yeVBlcmNlbnRpbGUiOjYuMzQsInRvdGFsVGVzdHMiOjQ5LCJ0ZXN0c1Bhc3NlZCI6NDl9fV19 -->

# 200. Number of Islands

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/number-of-islands/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/number-of-islands/submissions/2219542439/) | 267 ms (beats 26.01%) | 31.2 MB (beats 6.34%) | 49/49 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def valid(row, col):
            return 0 <= row < m and 0 <= col < n and grid[row][col] == "1"
        def dfs(row, col):
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    dfs(next_row, next_col)

        directions = [(0,-1),(0,1),(-1,0),(1,0)]
        island_count = 0
        seen = set()
        m = len(grid)
        n = len(grid[0])
        for row in range(m):
            for col in range(n):
                if grid[row][col] == "1" and (row, col) not in seen:
                    island_count += 1
                    seen.add((row, col))
                    dfs(row,col)

        return island_count
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
