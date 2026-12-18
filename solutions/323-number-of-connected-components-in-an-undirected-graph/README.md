<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibnVtYmVyLW9mLWNvbm5lY3RlZC1jb21wb25lbnRzLWluLWFuLXVuZGlyZWN0ZWQtZ3JhcGgiLCJwcm9ibGVtIjp7InRpdGxlIjoiTnVtYmVyIG9mIENvbm5lY3RlZCBDb21wb25lbnRzIGluIGFuIFVuZGlyZWN0ZWQgR3JhcGgiLCJmcm9udGVuZElkIjoiMzIzIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAwMzc0MDUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQxODoyODowOC44NThaIiwic3RhdHMiOnsicnVudGltZSI6IjggbXMiLCJtZW1vcnkiOiIyMS4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjI4LjM1LCJtZW1vcnlQZXJjZW50aWxlIjoyMS4yNSwidG90YWxUZXN0cyI6NDEsInRlc3RzUGFzc2VkIjo0MX19XX0= -->

# 323. Number of Connected Components in an Undirected Graph

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/submissions/2220037405/) | 8 ms (beats 28.35%) | 21.2 MB (beats 21.25%) | 41/41 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        graph = defaultdict(list)
        seen = set()
        ans = 0

        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)           

        def dfs(node):
            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    dfs(neighbor)
        
        for i in range(n):
            if i not in seen:
                seen.add(i)
                ans += 1
                dfs(i)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
