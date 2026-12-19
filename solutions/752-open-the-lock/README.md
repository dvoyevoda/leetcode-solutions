<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoib3Blbi10aGUtbG9jayIsInByb2JsZW0iOnsidGl0bGUiOiJPcGVuIHRoZSBMb2NrIiwiZnJvbnRlbmRJZCI6Ijc1MiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIwMTg4ODA4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTlUMDQ6Mjk6NDYuMzAwWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIzNTEgbXMiLCJtZW1vcnkiOiIyMC4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjU1LjQ3LCJtZW1vcnlQZXJjZW50aWxlIjo4NSwidG90YWxUZXN0cyI6NDksInRlc3RzUGFzc2VkIjo0OX19XX0= -->

# 752. Open the Lock

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/open-the-lock/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/open-the-lock/submissions/2220188808/) | 351 ms (beats 55.47%) | 20.2 MB (beats 85%) | 49/49 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        def neighbors(node):
            ans = []
            for i in range(4):
                num = int(node[i])
                for change in [-1,1]:
                    x = (num + change) % 10
                    ans.append(node[:i] + str(x) + node[i + 1:])
            return ans
        
        if "0000" in deadends:
            return -1
        
        queue = deque([("0000", 0)])
        seen = set(deadends)
        seen.add("0000")

        while queue:
            node, steps = queue.popleft()
            if node == target:
                return steps
            for neighbor in neighbors(node):
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, steps + 1))
        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
