<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1zdWJzZXF1ZW5jZS13aXRoLWxpbWl0ZWQtc3VtIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikxvbmdlc3QgU3Vic2VxdWVuY2UgV2l0aCBMaW1pdGVkIFN1bSIsImZyb250ZW5kSWQiOiIyMzg5IiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxNDczODY5IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMjM6NDM6MjEuOTE3WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxNiBtcyIsIm1lbW9yeSI6IjE5LjQgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NTcuNiwibWVtb3J5UGVyY2VudGlsZSI6NTQuODQsInRvdGFsVGVzdHMiOjU3LCJ0ZXN0c1Bhc3NlZCI6NTd9fV19 -->

# 2389. Longest Subsequence With Limited Sum

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-subsequence-with-limited-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-subsequence-with-limited-sum/submissions/2221473869/) | 16 ms (beats 57.6%) | 19.4 MB (beats 54.84%) | 57/57 | 2026-12-20 |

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
            left, right = 0, len(prefix_sum) - 1

            while left <= right:
                middle = (left + right) // 2
                if prefix_sum[middle] <= query:
                    left = middle + 1
                else:
                    right = middle - 1
            ans.append(left)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
