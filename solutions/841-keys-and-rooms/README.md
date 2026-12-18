<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoia2V5cy1hbmQtcm9vbXMiLCJwcm9ibGVtIjp7InRpdGxlIjoiS2V5cyBhbmQgUm9vbXMiLCJmcm9udGVuZElkIjoiODQxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAwMjAzMjciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQxODowMDo0MS4yODdaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIyMC4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6MTkuMjIsInRvdGFsVGVzdHMiOjcwLCJ0ZXN0c1Bhc3NlZCI6NzB9fV19 -->

# 841. Keys and Rooms

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/keys-and-rooms/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/keys-and-rooms/submissions/2220020327/) | 0 ms (beats 100%) | 20.2 MB (beats 19.22%) | 70/70 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        seen = {0}

        def dfs(room):
            for key in room:
                if key not in seen:
                    seen.add(key)
                    dfs(rooms[key])
        dfs(rooms[0])
        return len(seen) == len(rooms)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
