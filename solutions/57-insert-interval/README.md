<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW5zZXJ0LWludGVydmFsIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikluc2VydCBJbnRlcnZhbCIsImZyb250ZW5kSWQiOiI1NyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI2MzE5NjMyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjhUMDQ6MzY6NDcuNzU4WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjEuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2My43LCJtZW1vcnlQZXJjZW50aWxlIjoyMy4wMywidG90YWxUZXN0cyI6MTU4LCJ0ZXN0c1Bhc3NlZCI6MTU4fX1dfQ== -->

# 57. Insert Interval

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/insert-interval/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/insert-interval/submissions/2226319632/) | 1 ms (beats 63.7%) | 21.5 MB (beats 23.03%) | 158/158 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        intervals.append(newInterval)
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
