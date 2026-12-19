<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiMDEtbWF0cml4IiwicHJvYmxlbSI6eyJ0aXRsZSI6IjAxIE1hdHJpeCIsImZyb250ZW5kSWQiOiI1NDIiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDEzMTE1OSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDAxOjE4OjQ5LjMzOFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTY4IG1zIiwibWVtb3J5IjoiMjIuNyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxOC42LCJtZW1vcnlQZXJjZW50aWxlIjoyNC4zNywidG90YWxUZXN0cyI6NTAsInRlc3RzUGFzc2VkIjo1MH19XX0= -->

# 542. 01 Matrix

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/01-matrix/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/01-matrix/submissions/2220131159/) | 168 ms (beats 18.6%) | 22.7 MB (beats 24.37%) | 50/50 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        def valid(row, col):
            return 0 <= row < m and 0 <= col < n
        m = len(mat)
        n = len(mat[0])
        seen = set()
        queue = deque()

        for row in range(m):
            for col in range(n):
                if mat[row][col] == 0:
                    # row, col, distance
                    queue.append((row, col, 1))
                    seen.add((row, col))

        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        while queue:
            row, col, steps = queue.popleft()
            for dx, dy in directions:
                next_row, next_col = row + dy, col + dx
                if valid(next_row, next_col) and (next_row, next_col) not in seen:
                    seen.add((next_row, next_col))
                    queue.append((next_row, next_col, steps + 1))
                    mat[next_row][next_col] = steps
        return mat
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
