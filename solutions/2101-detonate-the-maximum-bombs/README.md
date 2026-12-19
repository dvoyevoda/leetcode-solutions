<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGV0b25hdGUtdGhlLW1heGltdW0tYm9tYnMiLCJwcm9ibGVtIjp7InRpdGxlIjoiRGV0b25hdGUgdGhlIE1heGltdW0gQm9tYnMiLCJmcm9udGVuZElkIjoiMjEwMSIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwNjg1MTQ3IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTlUMTc6MDc6NDQuMjM1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiI0MjEgbXMiLCJtZW1vcnkiOiIyMS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjQ4Ljc0LCJtZW1vcnlQZXJjZW50aWxlIjoxMy44NSwidG90YWxUZXN0cyI6MTk5LCJ0ZXN0c1Bhc3NlZCI6MTk5fX1dfQ== -->

# 2101. Detonate the Maximum Bombs

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/detonate-the-maximum-bombs/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/detonate-the-maximum-bombs/submissions/2220685147/) | 421 ms (beats 48.74%) | 21.3 MB (beats 13.85%) | 199/199 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        def neighbors(bomb):
            count = 1
            for neigbor in graph[bomb]:
                if neigbor not in seen:
                    seen.add(neigbor)
                    count += neighbors(neigbor)
            return count

        graph = defaultdict(list)

        for i in range(len(bombs)):
            x1, y1, r1 = bombs[i]
            for j in range(len(bombs)):
                x2, y2, _ = bombs[j]

                if (x1 - x2)**2 + (y1 - y2)**2 <= r1**2 and i != j: 
                    graph[i].append(j)
        
        maximum = 0

        for i in range(len(bombs)):
            seen = set()
            if i not in seen:
                seen.add(i)
                maximum = max(maximum, neighbors(i))

        return maximum
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
