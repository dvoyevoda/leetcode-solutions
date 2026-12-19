<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2hvcnRlc3QtcGF0aC13aXRoLWFsdGVybmF0aW5nLWNvbG9ycyIsInByb2JsZW0iOnsidGl0bGUiOiJTaG9ydGVzdCBQYXRoIHdpdGggQWx0ZXJuYXRpbmcgQ29sb3JzIiwiZnJvbnRlbmRJZCI6IjExMjkiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDEzODcyOSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDAxOjU5OjU2LjUwNloiLCJzdGF0cyI6eyJydW50aW1lIjoiMyBtcyIsIm1lbW9yeSI6IjE5LjUgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NTEuNDcsIm1lbW9yeVBlcmNlbnRpbGUiOjIzLjM3LCJ0b3RhbFRlc3RzIjo5MSwidGVzdHNQYXNzZWQiOjkxfX1dfQ== -->

# 1129. Shortest Path with Alternating Colors

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/shortest-path-with-alternating-colors/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/shortest-path-with-alternating-colors/submissions/2220138729/) | 3 ms (beats 51.47%) | 19.5 MB (beats 23.37%) | 91/91 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        RED = 0
        BLUE = 1
        
        graph = defaultdict(lambda: defaultdict(list))
        for x, y in redEdges:
            graph[RED][x].append(y)
        for x, y in blueEdges:
            graph[BLUE][x].append(y)

        ans = [float("inf")] * n
        queue = deque([(0, RED, 0), (0, BLUE, 0)])
        seen = {(0, RED), (0, BLUE)}   

        while queue:
            node, color, steps = queue.popleft()
            ans[node] = min(ans[node], steps)

            for neighbor in graph[color][node]:
                if (neighbor, 1 - color) not in seen:
                    seen.add((neighbor, 1 - color))
                    queue.append((neighbor, 1 - color, steps + 1))

        return [x if x != float("inf") else -1 for x in ans]   
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
