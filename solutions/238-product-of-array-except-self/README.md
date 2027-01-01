<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicHJvZHVjdC1vZi1hcnJheS1leGNlcHQtc2VsZiIsInByb2JsZW0iOnsidGl0bGUiOiJQcm9kdWN0IG9mIEFycmF5IEV4Y2VwdCBTZWxmIiwiZnJvbnRlbmRJZCI6IjIzOCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI5MTUyMDYwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjctMDEtMDFUMDE6MDQ6MDkuMDY1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyOSBtcyIsIm1lbW9yeSI6IjI1LjggTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MzcuOSwibWVtb3J5UGVyY2VudGlsZSI6MzkuMDUsInRvdGFsVGVzdHMiOjI1LCJ0ZXN0c1Bhc3NlZCI6MjV9fV19 -->

# 238. Product of Array Except Self

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/product-of-array-except-self/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/product-of-array-except-self/submissions/2229152060/) | 29 ms (beats 37.9%) | 25.8 MB (beats 39.05%) | 25/25 | 2027-01-01 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # 1 2 6 24      prefix 
        # 24 24 12 4    suffix

        # 1 2 3 4       nums
        # 24 12 8 6     ans

        """
        prefix 
        1
        1 x 2
        1 x 2 x 3
        1 x 2 x 3 x 4

        suffix
        1 x 2 x 3 x 4      
        1 x 2 x 3
        1 x 2
        1

        ans
        2 x 3 x 4
        1 x 3 x 4
        1 x 2 x 4
        1 x 2 x 3
        """
        answer = [1] * len(nums)
        suffix = 1

        for i in range(len(nums) - 1):
            answer[i + 1] = nums[i] * answer[i]

        for i in range(len(nums)-1, 0, -1):
            suffix *= nums[i]
            answer[i - 1] = suffix * answer[i - 1]
        return answer
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
