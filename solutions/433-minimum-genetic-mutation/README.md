<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1nZW5ldGljLW11dGF0aW9uIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbmltdW0gR2VuZXRpYyBNdXRhdGlvbiIsImZyb250ZW5kSWQiOiI0MzMiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIyMDIwNzg0MSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTE5VDA1OjAzOjI0LjY4MloiLCJzdGF0cyI6eyJydW50aW1lIjoiMSBtcyIsIm1lbW9yeSI6IjE5LjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MjEuNSwibWVtb3J5UGVyY2VudGlsZSI6MTUuMjksInRvdGFsVGVzdHMiOjIwLCJ0ZXN0c1Bhc3NlZCI6MjB9fV19 -->

# 433. Minimum Genetic Mutation

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-genetic-mutation/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-genetic-mutation/submissions/2220207841/) | 1 ms (beats 21.5%) | 19.3 MB (beats 15.29%) | 20/20 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        def neighbors(node):
            ans = []
            for i in range(8):
                char = node[i]
                char_choices = set(['A','C','G','T'])
                char_choices.discard(char)

                for change in char_choices:
                    mutation = node[:i] + change + node[i + 1:]
                    if mutation in bank:
                        ans.append(mutation)
            
            return ans
        
        queue = deque([(startGene, 0)])
        seen = {startGene}

        while queue:
            node, steps = queue.popleft()
            if node == endGene:
                return steps
            
            for neighbor in neighbors(node):
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, steps + 1))
        return -1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
