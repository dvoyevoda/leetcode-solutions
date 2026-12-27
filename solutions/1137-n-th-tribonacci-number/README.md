<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibi10aC10cmlib25hY2NpLW51bWJlciIsInByb2JsZW0iOnsidGl0bGUiOiJOLXRoIFRyaWJvbmFjY2kgTnVtYmVyIiwiZnJvbnRlbmRJZCI6IjExMzciLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjYyMTI1MzMiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yN1QyMTozNTo1MC43NjdaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIxOS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6MjQsInRvdGFsVGVzdHMiOjM4LCJ0ZXN0c1Bhc3NlZCI6Mzh9fV19 -->

# 1137. N-th Tribonacci Number

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/n-th-tribonacci-number/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/n-th-tribonacci-number/submissions/2226212533/) | 0 ms (beats 100%) | 19.3 MB (beats 24%) | 38/38 | 2026-12-27 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def tribonacci(self, n: int) -> int:
        @cache
        def dp(num):
            if num == 0:
                return 0
            if num == 1 or num == 2:
                return 1
            
            return dp(num - 1) + dp(num - 2) + dp(num - 3)
        
        return dp(n)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
