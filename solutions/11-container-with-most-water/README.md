<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY29udGFpbmVyLXdpdGgtbW9zdC13YXRlciIsInByb2JsZW0iOnsidGl0bGUiOiJDb250YWluZXIgV2l0aCBNb3N0IFdhdGVyIiwiZnJvbnRlbmRJZCI6IjExIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjc2OTI0NDciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yOVQxOTo0MToxNC45MjlaIiwic3RhdHMiOnsicnVudGltZSI6Ijc0IG1zIiwibWVtb3J5IjoiMjkuNCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1LjAzLCJtZW1vcnlQZXJjZW50aWxlIjo4Ni43NiwidG90YWxUZXN0cyI6NjUsInRlc3RzUGFzc2VkIjo2NX19XX0= -->

# 11. Container With Most Water

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/container-with-most-water/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/container-with-most-water/submissions/2227692447/) | 74 ms (beats 5.03%) | 29.4 MB (beats 86.76%) | 65/65 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:

    def maxArea(self, height: list[int]) -> int:
        def getArea(left, right):
            return min(height[left], height[right]) * (right - left)

        n = len(height)
        left, right = 0, n - 1
        max_area = 0

        while left < right:
            max_area = max(max_area, getArea(left, right))

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_area
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
