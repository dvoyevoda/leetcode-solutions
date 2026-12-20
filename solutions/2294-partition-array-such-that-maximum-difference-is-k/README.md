<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicGFydGl0aW9uLWFycmF5LXN1Y2gtdGhhdC1tYXhpbXVtLWRpZmZlcmVuY2UtaXMtayIsInByb2JsZW0iOnsidGl0bGUiOiJQYXJ0aXRpb24gQXJyYXkgU3VjaCBUaGF0IE1heGltdW0gRGlmZmVyZW5jZSBJcyBLIiwiZnJvbnRlbmRJZCI6IjIyOTQiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDg0Njk1NCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTIwVDAyOjMxOjM0LjI3OVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTA3IG1zIiwibWVtb3J5IjoiMzIuNiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjozMS40OCwibWVtb3J5UGVyY2VudGlsZSI6ODkuODQsInRvdGFsVGVzdHMiOjkzLCJ0ZXN0c1Bhc3NlZCI6OTN9fV19 -->

# 2294. Partition Array Such That Maximum Difference Is K

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/partition-array-such-that-maximum-difference-is-k/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/partition-array-such-that-maximum-difference-is-k/submissions/2220846954/) | 107 ms (beats 31.48%) | 32.6 MB (beats 89.84%) | 93/93 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def partitionArray(self, nums: list[int], k: int) -> int:
        nums.sort()
        count = 1

        curr_min = nums[0]
        curr_max = nums[0]
        for num in nums:
            curr_max = max(curr_max, num)

            if curr_max - curr_min > k:
                count += 1
                curr_min = num
        return count
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
