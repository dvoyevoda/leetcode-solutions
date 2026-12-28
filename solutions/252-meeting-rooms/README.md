<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWVldGluZy1yb29tcyIsInByb2JsZW0iOnsidGl0bGUiOiJNZWV0aW5nIFJvb21zIiwiZnJvbnRlbmRJZCI6IjI1MiIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyNjMxMzIwNiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTI4VDA0OjI0OjU2LjU2NFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMyBtcyIsIm1lbW9yeSI6IjIxLjQgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NjQuMDEsIm1lbW9yeVBlcmNlbnRpbGUiOjI2LjQsInRvdGFsVGVzdHMiOjc5LCJ0ZXN0c1Bhc3NlZCI6Nzl9fV19 -->

# 252. Meeting Rooms

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/meeting-rooms/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/meeting-rooms/submissions/2226313206/) | 3 ms (beats 64.01%) | 21.4 MB (beats 26.4%) | 79/79 | 2026-12-28 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        intervals.sort()

        latest = 0

        for interval in intervals:
            if interval[0] < latest:
                return False
            latest = interval[1]

        return True
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
