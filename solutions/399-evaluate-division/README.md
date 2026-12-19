<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZXZhbHVhdGUtZGl2aXNpb24iLCJwcm9ibGVtIjp7InRpdGxlIjoiRXZhbHVhdGUgRGl2aXNpb24iLCJmcm9udGVuZElkIjoiMzk5IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAyMDE0ODIiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQwNDo1MjoxMC45OTJaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIxOS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6ODcuMDUsInRvdGFsVGVzdHMiOjI5LCJ0ZXN0c1Bhc3NlZCI6Mjl9fV19 -->

# 399. Evaluate Division

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/evaluate-division/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/evaluate-division/submissions/2220201482/) | 0 ms (beats 100%) | 19.3 MB (beats 87.05%) | 29/29 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        def answer_query(start, end):
            if start not in graph:
                return float(-1.0)

            seen = {start}
            stack = [(start, 1)]

            while stack:
                node, ratio = stack.pop()
                if node == end:
                    return ratio

                for neighbor in graph[node]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append((neighbor, ratio * graph[node][neighbor]))
            
            return float(-1.0)

        graph = defaultdict(dict)
        for i in range(len(equations)):
            numerator, denominator = equations[i]
            val = values[i]
            graph[numerator][denominator] = val
            graph[denominator][numerator] = 1/val

        ans = []

        for numerator, denominator in queries:
            ans.append(answer_query(numerator, denominator))
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
