<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1zdWJzZXF1ZW5jZS13aXRoLWxpbWl0ZWQtc3VtIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikxvbmdlc3QgU3Vic2VxdWVuY2UgV2l0aCBMaW1pdGVkIFN1bSIsImZyb250ZW5kSWQiOiIyMzg5IiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxNDczMTA4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMjM6Mzg6NDcuMTA0WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyNTYgbXMiLCJtZW1vcnkiOiIxOS41IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjcuMDMsIm1lbW9yeVBlcmNlbnRpbGUiOjI2LjM4LCJ0b3RhbFRlc3RzIjo1NywidGVzdHNQYXNzZWQiOjU3fX1dfQ== -->

# 2389. Longest Subsequence With Limited Sum

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-subsequence-with-limited-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-subsequence-with-limited-sum/submissions/2221473108/) | 256 ms (beats 7.03%) | 19.5 MB (beats 26.38%) | 57/57 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        ans = []

        prefix_sum = [nums[0]]

        for i in range(1, len(nums)):
            prefix_sum.append(nums[i] + prefix_sum[-1])

        for query in queries:
            count = 0
            for n in prefix_sum:
                if n <= query:
                    count += 1
            ans.append(count)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
