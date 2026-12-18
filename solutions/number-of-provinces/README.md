<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibnVtYmVyLW9mLXByb3ZpbmNlcyIsInByb2JsZW0iOnsidGl0bGUiOiJOdW1iZXIgb2YgUHJvdmluY2VzIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxOTUwMjE3NiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE4VDAyOjQ1OjM5LjIzOVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMiBtcyIsIm1lbW9yeSI6IjIwLjggTUIiLCJydW50aW1lUGVyY2VudGlsZSI6OTguMDIsIm1lbW9yeVBlcmNlbnRpbGUiOjM5LjM1LCJ0b3RhbFRlc3RzIjoxMTQsInRlc3RzUGFzc2VkIjoxMTR9fV19 -->

# Number of Provinces

[View on LeetCode](https://leetcode.com/problems/number-of-provinces/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/number-of-provinces/submissions/2219502176/) | 2 ms (beats 98.02%) | 20.8 MB (beats 39.35%) | 114/114 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        graph_map = defaultdict(list)
        n = len(isConnected)
        for i in range(n):
            for j in range(i+1, n):
                if isConnected[i][j] == 1:
                    graph_map[i].append(j)
                    graph_map[j].append(i)

        seen = set()
        ans = 0
        
        def dfs(node):
            seen.add(node)
            for neighbor in graph_map[node]:
                if neighbor not in seen:
                    dfs(neighbor)
        
        for i in range(n):
            if i not in seen:
                dfs(i)
                ans+=1

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
