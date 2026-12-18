<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC1pZi1wYXRoLWV4aXN0cy1pbi1ncmFwaCIsInByb2JsZW0iOnsidGl0bGUiOiJGaW5kIGlmIFBhdGggRXhpc3RzIGluIEdyYXBoIiwiZnJvbnRlbmRJZCI6IjE5NzEiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTk1NjgzMzYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQwNToxMjoxNC42OTdaIiwic3RhdHMiOnsicnVudGltZSI6IjU0NCBtcyIsIm1lbW9yeSI6IjE5NC45IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjMyLjQ4LCJtZW1vcnlQZXJjZW50aWxlIjo3LjIzLCJ0b3RhbFRlc3RzIjozNywidGVzdHNQYXNzZWQiOjM3fX1dfQ== -->

# 1971. Find if Path Exists in Graph

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-if-path-exists-in-graph/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-if-path-exists-in-graph/submissions/2219568336/) | 544 ms (beats 32.48%) | 194.9 MB (beats 7.23%) | 37/37 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph = defaultdict(list)
        seen = set()

        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)
        
        def dfs(node):
            if node == destination:
                return True
            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    if dfs(neighbor):
                        return True
            return False


        return dfs(source)

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
