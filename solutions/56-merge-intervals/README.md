<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWVyZ2UtaW50ZXJ2YWxzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1lcmdlIEludGVydmFscyIsImZyb250ZW5kSWQiOiI1NiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MzE3ODcyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjhUMDQ6MzM6MzcuMzQ3WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI4IG1zIiwibWVtb3J5IjoiMjMuNCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1MS4yMSwibWVtb3J5UGVyY2VudGlsZSI6Ni4yLCJ0b3RhbFRlc3RzIjoxNzIsInRlc3RzUGFzc2VkIjoxNzJ9fV19 -->

# 56. Merge Intervals

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/merge-intervals/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/merge-intervals/submissions/2226317872/) | 8 ms (beats 51.21%) | 23.4 MB (beats 6.2%) | 172/172 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        ans = []


        for start, end in intervals:

            if ans and start <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([start, end])

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
