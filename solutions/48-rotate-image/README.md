<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicm90YXRlLWltYWdlIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlJvdGF0ZSBJbWFnZSIsImZyb250ZW5kSWQiOiI0OCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI3Nzg2MDY5IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzBUMDI6MDM6NDQuNjU3WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjI5LjU2LCJ0b3RhbFRlc3RzIjoyMSwidGVzdHNQYXNzZWQiOjIxfX1dfQ== -->

# 48. Rotate Image

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/rotate-image/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/rotate-image/submissions/2227786069/) | 0 ms (beats 100%) | 19.2 MB (beats 29.56%) | 21/21 | 2026-12-30 |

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

        # transpose

        for r in range(n):
            for c in range(r + 1, n):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        # reverse
        for row in matrix:
            row.reverse()

        

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
