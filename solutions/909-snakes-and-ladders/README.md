<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic25ha2VzLWFuZC1sYWRkZXJzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlNuYWtlcyBhbmQgTGFkZGVycyIsImZyb250ZW5kSWQiOiI5MDkiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDE0NzM5MCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDAyOjM5OjMxLjQyOFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTggbXMiLCJtZW1vcnkiOiIxOS4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjc0LjY0LCJtZW1vcnlQZXJjZW50aWxlIjo0Ni42MiwidG90YWxUZXN0cyI6MjE3LCJ0ZXN0c1Bhc3NlZCI6MjE3fX1dfQ== -->

# 909. Snakes and Ladders

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/snakes-and-ladders/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/snakes-and-ladders/submissions/2220147390/) | 18 ms (beats 74.64%) | 19.2 MB (beats 46.62%) | 217/217 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        def get_coords(square):
            r_from_bottom = (square - 1) // n
            c_offset = (square - 1) % n
            r = n - 1 - r_from_bottom
            c = c_offset if r_from_bottom % 2 == 0 else n - 1 - c_offset
            return r, c

        visited = {1}
        n = len(board)
        queue = deque([(1, 0)]) # curr square, moves
        target = n*n

        while queue:
            curr, moves = queue.popleft()

            for die in range(1,7):
                nxt = curr + die
                if nxt > target:
                    break

                r, c = get_coords(nxt)

                dest = board[r][c] if board[r][c] != -1 else nxt

                if dest == target:
                    return moves + 1
                if dest not in visited:
                    visited.add(dest)
                    queue.append((dest, moves + 1))

        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
