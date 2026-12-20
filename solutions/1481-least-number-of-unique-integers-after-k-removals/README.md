<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibGVhc3QtbnVtYmVyLW9mLXVuaXF1ZS1pbnRlZ2Vycy1hZnRlci1rLXJlbW92YWxzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkxlYXN0IE51bWJlciBvZiBVbmlxdWUgSW50ZWdlcnMgYWZ0ZXIgSyBSZW1vdmFscyIsImZyb250ZW5kSWQiOiIxNDgxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjA4OTMzMjciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0yMFQwMzoxMDo1Ni4zODZaIiwic3RhdHMiOnsicnVudGltZSI6IjMwOSBtcyIsIm1lbW9yeSI6IjM1LjkgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6ODcuMDgsIm1lbW9yeVBlcmNlbnRpbGUiOjYzLjI4LCJ0b3RhbFRlc3RzIjo0MywidGVzdHNQYXNzZWQiOjQzfX1dfQ== -->

# 1481. Least Number of Unique Integers after K Removals

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/submissions/2220893327/) | 309 ms (beats 87.08%) | 35.9 MB (beats 63.28%) | 43/43 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
from collections import Counter

class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        counts = Counter(arr)
        uniques = len(counts)

        freq_list = sorted(counts.values())

        for freq in freq_list:
            if freq <= k:
                k -= freq
                uniques -= 1
            else:
                break
        return uniques
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
