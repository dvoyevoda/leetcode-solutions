<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmVkdWNlLWFycmF5LXNpemUtdG8tdGhlLWhhbGYiLCJwcm9ibGVtIjp7InRpdGxlIjoiUmVkdWNlIEFycmF5IFNpemUgdG8gVGhlIEhhbGYiLCJmcm9udGVuZElkIjoiMTMzOCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxMjk5MDUwIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMTU6NTg6MDMuMzgwWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIzMyBtcyIsIm1lbW9yeSI6IjM2LjIgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6ODQuMzYsIm1lbW9yeVBlcmNlbnRpbGUiOjU4LjU4LCJ0b3RhbFRlc3RzIjozMywidGVzdHNQYXNzZWQiOjMzfX1dfQ== -->

# 1338. Reduce Array Size to The Half

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/reduce-array-size-to-the-half/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/reduce-array-size-to-the-half/submissions/2221299050/) | 33 ms (beats 84.36%) | 36.2 MB (beats 58.58%) | 33/33 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        n = len(arr)
        target = n / 2
        ans = 0
        counts = Counter(arr)

        for count in sorted(counts.values(), reverse = True):
            n -= count
            ans += 1
            if n <= target:
                return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
