<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiM3N1bSIsInByb2JsZW0iOnsidGl0bGUiOiIzU3VtIiwiZnJvbnRlbmRJZCI6IjE1IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjc3MTM0NjciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yOVQyMDo0MDo0MC42NTNaIiwic3RhdHMiOnsicnVudGltZSI6IjYzNCBtcyIsIm1lbW9yeSI6IjIyLjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NTcuNTIsIm1lbW9yeVBlcmNlbnRpbGUiOjMxLjQ5LCJ0b3RhbFRlc3RzIjozMTYsInRlc3RzUGFzc2VkIjozMTZ9fV19 -->

# 15. 3Sum

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/3sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/3sum/submissions/2227713467/) | 634 ms (beats 57.52%) | 22.3 MB (beats 31.49%) | 316/316 | 2026-12-29 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans = []
        nums.sort()
        n = len(nums)

        for i in range(n):
            
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, n - 1

            while left < right:
                curr = nums[left] + nums[right] + nums[i]

                if curr < 0:
                    left += 1
                elif curr > 0:
                    right -= 1
                else:
                    ans.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return ans 
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
