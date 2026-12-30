<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicm90YXRlLWltYWdlIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlJvdGF0ZSBJbWFnZSIsImZyb250ZW5kSWQiOiI0OCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI3Nzg0Nzg0IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzBUMDE6NTg6MzEuNjU4WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjI5LjU2LCJ0b3RhbFRlc3RzIjoyMSwidGVzdHNQYXNzZWQiOjIxfX1dfQ== -->

# 48. Rotate Image

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/rotate-image/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/rotate-image/submissions/2227784784/) | 0 ms (beats 100%) | 19.2 MB (beats 29.56%) | 21/21 | 2026-12-30 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        new_matrix = [[' '] * n for _ in range(n)]
        
       # 0 0 - > 0 3
       # 0 1 - > 1 3
       # 0 2 - > 2 3

      #  1 0 - > 0 2
      #  1 1 - > 1 2
       # 1 2 - > 2 2
      #  1 3 - > 3 2

        n = len(matrix)

        for i in range(n):
            for j in range(n):
                new_matrix[j][n - i - 1] = matrix[i][j]
        
        matrix[:] = new_matrix
        print(new_matrix)

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
