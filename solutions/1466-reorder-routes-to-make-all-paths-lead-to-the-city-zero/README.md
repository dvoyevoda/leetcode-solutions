<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmVvcmRlci1yb3V0ZXMtdG8tbWFrZS1hbGwtcGF0aHMtbGVhZC10by10aGUtY2l0eS16ZXJvIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlJlb3JkZXIgUm91dGVzIHRvIE1ha2UgQWxsIFBhdGhzIExlYWQgdG8gdGhlIENpdHkgWmVybyIsImZyb250ZW5kSWQiOiIxNDY2IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTk1NTYzNTMiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQwNDo1MjozOS42MzNaIiwic3RhdHMiOnsicnVudGltZSI6IjE2OSBtcyIsIm1lbW9yeSI6IjkwLjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NDEuMzksIm1lbW9yeVBlcmNlbnRpbGUiOjE5LjM3LCJ0b3RhbFRlc3RzIjo3NywidGVzdHNQYXNzZWQiOjc3fX1dfQ== -->

# 1466. Reorder Routes to Make All Paths Lead to the City Zero

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/submissions/2219556353/) | 169 ms (beats 41.39%) | 90.3 MB (beats 19.37%) | 77/77 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph = defaultdict(list)
        roads = set()
        for x, y in connections:
            graph[x].append(y)
            graph[y].append(x)
            roads.add((x,y))
        
        def dfs(node):
            ans = 0
            for neighbor in graph[node]:
                if neighbor not in seen:
                    if (node, neighbor) in roads:
                        ans += 1
                    seen.add(neighbor)
                    ans += dfs(neighbor)
            return ans
        seen = {0}
        return dfs(0)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
