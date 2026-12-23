<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic3Vic2V0cyIsInByb2JsZW0iOnsidGl0bGUiOiJTdWJzZXRzIiwiZnJvbnRlbmRJZCI6Ijc4IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjIyNDg5NDEiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMlQwMzo1OTozMS4xMTlaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIxOS40IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6MzAuNzYsInRvdGFsVGVzdHMiOjEwLCJ0ZXN0c1Bhc3NlZCI6MTB9fV19 -->

# 78. Subsets

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/subsets/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/subsets/submissions/2222248941/) | 0 ms (beats 100%) | 19.4 MB (beats 30.76%) | 10/10 | 2026-12-22 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        def backtrack(curr, i):

            ans.append(curr.copy())
            for j in range(i, len(nums)):
                curr.append(nums[j])
                backtrack(curr, j + 1)
                curr.pop()
            
        ans = []
        backtrack([], 0)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
