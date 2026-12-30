<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiM3N1bS1jbG9zZXN0IiwicHJvYmxlbSI6eyJ0aXRsZSI6IjNTdW0gQ2xvc2VzdCIsImZyb250ZW5kSWQiOiIxNiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI3NzcyNTAzIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMzBUMDE6MDc6MDEuMzE5WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI0NTIgbXMiLCJtZW1vcnkiOiIxOS40IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjExLjEsIm1lbW9yeVBlcmNlbnRpbGUiOjEzLjI4LCJ0b3RhbFRlc3RzIjoxMTAsInRlc3RzUGFzc2VkIjoxMTB9fV19 -->

# 16. 3Sum Closest

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/3sum-closest/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/3sum-closest/submissions/2227772503/) | 452 ms (beats 11.1%) | 19.4 MB (beats 13.28%) | 110/110 | 2026-12-30 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        ans = -inf
        nums.sort()
        n = len(nums)

        for i in range(n):

            left, right = i + 1, n - 1

            while left < right:
                curr = nums[left] + nums[right] + nums[i]

                if curr < target:
                    left += 1
                elif curr > target:
                    right -= 1   
                else:
                    left += 1
                    right -= 1

                if abs(curr - target) < abs(ans - target):
                    ans = curr

        return ans      
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
