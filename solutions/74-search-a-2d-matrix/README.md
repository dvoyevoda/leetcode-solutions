<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2VhcmNoLWEtMmQtbWF0cml4IiwicHJvYmxlbSI6eyJ0aXRsZSI6IlNlYXJjaCBhIDJEIE1hdHJpeCIsImZyb250ZW5kSWQiOiI3NCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxNDY2ODcxIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMjI6NTY6NTguMTk5WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjE0LjMzLCJ0b3RhbFRlc3RzIjoxMzMsInRlc3RzUGFzc2VkIjoxMzN9fV19 -->

# 74. Search a 2D Matrix

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/search-a-2d-matrix/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/search-a-2d-matrix/submissions/2221466871/) | 0 ms (beats 100%) | 19.5 MB (beats 14.33%) | 133/133 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1

        while left <= right:
            middle = (left + right) // 2

            row = middle // n
            col = middle % n

            num = matrix[row][col]

            if num == target:
                return True
            elif num < target:
                left = middle + 1
            elif num > target:
                right = middle - 1
            
        return False

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
