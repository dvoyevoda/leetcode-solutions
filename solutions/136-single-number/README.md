<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2luZ2xlLW51bWJlciIsInByb2JsZW0iOnsidGl0bGUiOiJTaW5nbGUgTnVtYmVyIiwiZnJvbnRlbmRJZCI6IjEzNiIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjMwMjE2MCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI4VDA0OjAyOjQzLjYxOVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjIxLjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTAwLCJtZW1vcnlQZXJjZW50aWxlIjo1Mi41MywidG90YWxUZXN0cyI6NjEsInRlc3RzUGFzc2VkIjo2MX19XX0= -->

# 136. Single Number

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/single-number/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/single-number/submissions/2226302160/) | 0 ms (beats 100%) | 21.2 MB (beats 52.53%) | 61/61 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        mask = 0
        for num in nums:
            mask ^= num
        return mask
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
