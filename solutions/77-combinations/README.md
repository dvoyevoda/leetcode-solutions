<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY29tYmluYXRpb25zIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkNvbWJpbmF0aW9ucyIsImZyb250ZW5kSWQiOiI3NyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIyMjU1MTgyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjJUMDQ6MTE6MDQuMDY1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxMTMgbXMiLCJtZW1vcnkiOiI2MS40IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjY1LjcyLCJtZW1vcnlQZXJjZW50aWxlIjozMC4wNSwidG90YWxUZXN0cyI6MjcsInRlc3RzUGFzc2VkIjoyN319XX0= -->

# 77. Combinations

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/combinations/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/combinations/submissions/2222255182/) | 113 ms (beats 65.72%) | 61.4 MB (beats 30.05%) | 27/27 | 2026-12-22 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        def backtrack(curr, i):
            if len(curr) >= k:
                ans.append(curr.copy())
                return

            for j in range(i, n + 1):
                curr.append(j)
                backtrack(curr, j + 1)
                curr.pop()

        ans = []
        backtrack([], 1)
        return ans   
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
