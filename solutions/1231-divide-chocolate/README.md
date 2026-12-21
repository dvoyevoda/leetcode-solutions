<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGl2aWRlLWNob2NvbGF0ZSIsInByb2JsZW0iOnsidGl0bGUiOiJEaXZpZGUgQ2hvY29sYXRlIiwiZnJvbnRlbmRJZCI6IjEyMzEiLCJkaWZmaWN1bHR5IjoiSGFyZCIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjIxMTI2OTkiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMVQxOToxMTowMy4zMzZaIiwic3RhdHMiOnsicnVudGltZSI6IjUzIG1zIiwibWVtb3J5IjoiMjAuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4Ni4yMiwibWVtb3J5UGVyY2VudGlsZSI6MTUuNzUsInRvdGFsVGVzdHMiOjIzLCJ0ZXN0c1Bhc3NlZCI6MjN9fV19 -->

# 1231. Divide Chocolate

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/divide-chocolate/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/divide-chocolate/submissions/2222112699/) | 53 ms (beats 86.22%) | 20.5 MB (beats 15.75%) | 23/23 | 2026-12-21 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:
        def check(threshold):
            pieces = 0
            running_sum = 0
            for chunk in sweetness:
                running_sum += chunk
                if running_sum >= threshold:
                    pieces += 1
                    running_sum = 0
            return pieces >= (k + 1)

        
        left = min(sweetness)
        right = sum(sweetness) // (k + 1)

        while left <= right:
            middle = (left + right) // 2

            if check(middle):
                left = middle + 1
            else:
                right = middle - 1
        return right
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
