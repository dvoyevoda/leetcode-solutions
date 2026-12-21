<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC10aGUtc21hbGxlc3QtZGl2aXNvci1naXZlbi1hLXRocmVzaG9sZCIsInByb2JsZW0iOnsidGl0bGUiOiJGaW5kIHRoZSBTbWFsbGVzdCBEaXZpc29yIEdpdmVuIGEgVGhyZXNob2xkIiwiZnJvbnRlbmRJZCI6IjEyODMiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMjEwNjEyMSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIxVDE4OjU2OjE4LjE4NloiLCJzdGF0cyI6eyJydW50aW1lIjoiMTAzIG1zIiwibWVtb3J5IjoiMjQuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo5OC4zNywibWVtb3J5UGVyY2VudGlsZSI6MjYuNiwidG90YWxUZXN0cyI6NzEsInRlc3RzUGFzc2VkIjo3MX19XX0= -->

# 1283. Find the Smallest Divisor Given a Threshold

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/submissions/2222106121/) | 103 ms (beats 98.37%) | 24.5 MB (beats 26.6%) | 71/71 | 2026-12-21 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def check(divisor):
            ans = []
            for num in nums:
                ans.append(ceil(num / divisor))
            return sum(ans) <= threshold

        left, right = 1, max(nums)

        while left <= right:
            middle = (left + right) // 2

            if check(middle):
                right = middle - 1
            else:
                left = middle + 1
        return left
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
