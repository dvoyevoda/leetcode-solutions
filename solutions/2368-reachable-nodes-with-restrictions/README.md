<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmVhY2hhYmxlLW5vZGVzLXdpdGgtcmVzdHJpY3Rpb25zIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlJlYWNoYWJsZSBOb2RlcyBXaXRoIFJlc3RyaWN0aW9ucyIsImZyb250ZW5kSWQiOiIyMzY4IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAxMTk0OTciLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQwMDoxMDo0Ni40MDVaIiwic3RhdHMiOnsicnVudGltZSI6IjE3OCBtcyIsIm1lbW9yeSI6IjExNy4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjI5LjIsIm1lbW9yeVBlcmNlbnRpbGUiOjEwLjg0LCJ0b3RhbFRlc3RzIjo2MiwidGVzdHNQYXNzZWQiOjYyfX1dfQ== -->

# 2368. Reachable Nodes With Restrictions

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/reachable-nodes-with-restrictions/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/reachable-nodes-with-restrictions/submissions/2220119497/) | 178 ms (beats 29.2%) | 117.1 MB (beats 10.84%) | 62/62 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def reachableNodes(self, n: int, edges: list[list[int]], restricted: list[int]) -> int:
        graph = defaultdict(list)
        nodes_visited = {0}
        restricted = set(restricted)
        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)

        def dfs(node):
            for neighbor in graph[node]:
                if neighbor not in restricted and neighbor not in nodes_visited:
                    nodes_visited.add(neighbor)
                    dfs(neighbor)
        
        dfs(0)

        return len(nodes_visited)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
