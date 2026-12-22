<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicGVybXV0YXRpb25zIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlBlcm11dGF0aW9ucyIsImZyb250ZW5kSWQiOiI0NiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIyMjQxMjQwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjJUMDM6NDQ6MDIuMTE3WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMTkuMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo3MC40NCwibWVtb3J5UGVyY2VudGlsZSI6OTMuNzMsInRvdGFsVGVzdHMiOjI2LCJ0ZXN0c1Bhc3NlZCI6MjZ9fV19 -->

# 46. Permutations

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/permutations/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/permutations/submissions/2222241240/) | 1 ms (beats 70.44%) | 19.2 MB (beats 93.73%) | 26/26 | 2026-12-22 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

        def backtrack(curr):
            if (len(curr) == len(nums)):
                ans.append(curr.copy())
                return


            for num in nums:
                if num not in curr:
                    curr.append(num)
                    backtrack(curr)
                    curr.pop()
        
        ans = []
        backtrack([])
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
