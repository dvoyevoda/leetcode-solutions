<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaGFtbWluZy1kaXN0YW5jZSIsInByb2JsZW0iOnsidGl0bGUiOiJIYW1taW5nIERpc3RhbmNlIiwiZnJvbnRlbmRJZCI6IjQ2MSIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjMwNzExNCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI4VDA0OjEyOjUyLjgyOVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5LjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjo2OS44MSwidG90YWxUZXN0cyI6MTQ5LCJ0ZXN0c1Bhc3NlZCI6MTQ5fX1dfQ== -->

# 461. Hamming Distance

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/hamming-distance/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/hamming-distance/submissions/2226307114/) | 0 ms (beats 100%) | 19.2 MB (beats 69.81%) | 149/149 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        return (x^y).bit_count()
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
