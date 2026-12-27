<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1mYWxsaW5nLXBhdGgtc3VtIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbmltdW0gRmFsbGluZyBQYXRoIFN1bSIsImZyb250ZW5kSWQiOiI5MzEiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjIxMTI2MiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI3VDIxOjMwOjA3LjgzNVoiLCJzdGF0cyI6eyJydW50aW1lIjoiNTAgbXMiLCJtZW1vcnkiOiIzMC42IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjI0LjAzLCJtZW1vcnlQZXJjZW50aWxlIjo5LjA1LCJ0b3RhbFRlc3RzIjo1MiwidGVzdHNQYXNzZWQiOjUyfX1dfQ== -->

# 931. Minimum Falling Path Sum

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-falling-path-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-falling-path-sum/submissions/2226211262/) | 50 ms (beats 24.03%) | 30.6 MB (beats 9.05%) | 52/52 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        @cache
        def dp(row, col):
            if row == 0:
                return matrix[0][col]


            return matrix[row][col] + min(
                dp(row - 1, col),
                dp(row - 1, max(0, col - 1)),
                dp(row - 1, min(col + 1, n - 1))
            )

        return min(dp(m - 1, col) for col in range(n))
        
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
