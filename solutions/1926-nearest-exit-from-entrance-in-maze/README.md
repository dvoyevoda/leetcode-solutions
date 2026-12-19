<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibmVhcmVzdC1leGl0LWZyb20tZW50cmFuY2UtaW4tbWF6ZSIsInByb2JsZW0iOnsidGl0bGUiOiJOZWFyZXN0IEV4aXQgZnJvbSBFbnRyYW5jZSBpbiBNYXplIiwiZnJvbnRlbmRJZCI6IjE5MjYiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDE0MjU3NyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDAyOjE4OjA5LjE4M1oiLCJzdGF0cyI6eyJydW50aW1lIjoiOTcgbXMiLCJtZW1vcnkiOiIyMS43IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjIxLjYsIm1lbW9yeVBlcmNlbnRpbGUiOjUuODYsInRvdGFsVGVzdHMiOjE5NCwidGVzdHNQYXNzZWQiOjE5NH19XX0= -->

# 1926. Nearest Exit from Entrance in Maze

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/submissions/2220142577/) | 97 ms (beats 21.6%) | 21.7 MB (beats 5.86%) | 194/194 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        def valid(row, col):
            return 0 <= row < m and 0 <= col < n and maze[row][col] == '.'

        m = len(maze)
        n = len(maze[0])
        seen = {(entrance[0], entrance[1])}
        queue = deque([(entrance[0], entrance[1], 0)])
        directions = [(0,1),(1,0),(-1,0),(0,-1)]

        while queue:
            row, col, steps = queue.popleft()
            if (col == 0 or col == n - 1 or row == 0 or row == m - 1) and ((row, col) != (entrance[0], entrance[1])):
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
