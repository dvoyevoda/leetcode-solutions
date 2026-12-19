<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2hvcnRlc3QtcGF0aC1pbi1iaW5hcnktbWF0cml4IiwicHJvYmxlbSI6eyJ0aXRsZSI6IlNob3J0ZXN0IFBhdGggaW4gQmluYXJ5IE1hdHJpeCIsImZyb250ZW5kSWQiOiIxMDkxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAxMjQ5NTYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQwMDo0MjoyNS41MjlaIiwic3RhdHMiOnsicnVudGltZSI6IjIzNyBtcyIsIm1lbW9yeSI6IjIwLjYgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTYuMzMsIm1lbW9yeVBlcmNlbnRpbGUiOjM5LjA5LCJ0b3RhbFRlc3RzIjo5MCwidGVzdHNQYXNzZWQiOjkwfX1dfQ== -->

# 1091. Shortest Path in Binary Matrix

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/shortest-path-in-binary-matrix/submissions/2220124956/) | 237 ms (beats 16.33%) | 20.6 MB (beats 39.09%) | 90/90 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1:
            return -1

        def valid(row, col):
            return 0 <= row < n and 0 <= col < n and grid[row][col] == 0
        
        n = len(grid)
        seen = {(0, 0)}
        queue = deque([(0,0,1)]) # row, col, steps
        directions = [(0, 1), (1, 0), (1, 1), (-1,-1),(-1,1),(1,-1),(0,-1),(-1,0)]

        while queue:
            row, col, steps = queue.popleft()
            if (row, col) == (n - 1, n - 1):
                return steps
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    queue.append((next_row, next_col, steps + 1))

        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
