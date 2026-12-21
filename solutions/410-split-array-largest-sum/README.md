<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic3BsaXQtYXJyYXktbGFyZ2VzdC1zdW0iLCJwcm9ibGVtIjp7InRpdGxlIjoiU3BsaXQgQXJyYXkgTGFyZ2VzdCBTdW0iLCJmcm9udGVuZElkIjoiNDEwIiwiZGlmZmljdWx0eSI6IkhhcmQiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIyMTE4NzI0IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjFUMTk6MjU6NTQuMTUyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4Mi40MiwibWVtb3J5UGVyY2VudGlsZSI6NDMuMjYsInRvdGFsVGVzdHMiOjM1LCJ0ZXN0c1Bhc3NlZCI6MzV9fV19 -->

# 410. Split Array Largest Sum

![Hard difficulty](https://img.shields.io/badge/Difficulty-Hard-BC303C?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/split-array-largest-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/split-array-largest-sum/submissions/2222118724/) | 2 ms (beats 82.42%) | 19.3 MB (beats 43.26%) | 35/35 | 2026-12-21 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def check(threshold):
            running_sum = 0
            parts = 1
            for num in nums:
                running_sum += num
                if running_sum > threshold:
                    parts += 1
                    running_sum = num
            return parts <= k

        
        left, right = max(nums), sum(nums)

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
