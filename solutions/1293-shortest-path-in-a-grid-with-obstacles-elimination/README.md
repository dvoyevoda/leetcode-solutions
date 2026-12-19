<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2hvcnRlc3QtcGF0aC1pbi1hLWdyaWQtd2l0aC1vYnN0YWNsZXMtZWxpbWluYXRpb24iLCJwcm9ibGVtIjp7InRpdGxlIjoiU2hvcnRlc3QgUGF0aCBpbiBhIEdyaWQgd2l0aCBPYnN0YWNsZXMgRWxpbWluYXRpb24iLCJmcm9udGVuZElkIjoiMTI5MyIsImRpZmZpY3VsdHkiOiJIYXJkIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDEzNTYxNyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDAxOjQzOjE0LjQ1OFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMzc3IG1zIiwibWVtb3J5IjoiMjguNiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoyOC45OCwibWVtb3J5UGVyY2VudGlsZSI6MjYuNjEsInRvdGFsVGVzdHMiOjU3LCJ0ZXN0c1Bhc3NlZCI6NTd9fV19 -->

# 1293. Shortest Path in a Grid with Obstacles Elimination

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/submissions/2220135617/) | 377 ms (beats 28.98%) | 28.6 MB (beats 26.61%) | 57/57 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        def valid(row, col):
            return 0 <= row < m and 0 <= col < n

        m = len(grid)
        n = len(grid[0])
        queue = deque([(0,0, k, 0)])
        seen = {(0,0,k)}
        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        while queue:
            row, col, remain, steps = queue.popleft()
            if row == m - 1 and col == n - 1:
                return steps 
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col):
                    if grid[next_row][next_col] == 0:
                        if (next_row, next_col, remain) not in seen:
                            seen.add((next_row, next_col, remain))
                            queue.append((next_row, next_col, remain, steps + 1))
                    elif remain and (next_row, next_col, remain - 1) not in seen:
                        seen.add((next_row, next_col, remain - 1))
                        queue.append((next_row, next_col, remain - 1, steps + 1))
        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
