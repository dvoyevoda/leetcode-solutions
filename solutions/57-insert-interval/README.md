<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW5zZXJ0LWludGVydmFsIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikluc2VydCBJbnRlcnZhbCIsImZyb250ZW5kSWQiOiI1NyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MzMxMjIzIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjhUMDQ6NTY6MTQuODQwWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIyIG1zIiwibWVtb3J5IjoiMjEuNCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoyMy45NSwibWVtb3J5UGVyY2VudGlsZSI6NDguNzMsInRvdGFsVGVzdHMiOjE1OCwidGVzdHNQYXNzZWQiOjE1OH19XX0= -->

# 57. Insert Interval

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/insert-interval/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/insert-interval/submissions/2226331223/) | 2 ms (beats 23.95%) | 21.4 MB (beats 48.73%) | 158/158 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        if not intervals:
            return [newInterval]
        ans = []
        added = False

        for start, end in intervals:
            if end >= newInterval[0] and not added:
                if start > newInterval[1]:
                    ans.append(newInterval)
                    added = True
                else:
                    ans.append([min(start, newInterval[0]), max(end, newInterval[1])])
                    added = True
                    continue

            if ans and start <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([start, end])

        if not added:
            ans.append(newInterval)

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
