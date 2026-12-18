<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1udW1iZXItb2YtdmVydGljZXMtdG8tcmVhY2gtYWxsLW5vZGVzIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ik1pbmltdW0gTnVtYmVyIG9mIFZlcnRpY2VzIHRvIFJlYWNoIEFsbCBOb2RlcyIsImZyb250ZW5kSWQiOiIxNTU3IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAwMjc5NzEiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOFQxODoxMjoyMC45ODdaIiwic3RhdHMiOnsicnVudGltZSI6IjYyIG1zIiwibWVtb3J5IjoiNDguMiBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxNC4wOCwibWVtb3J5UGVyY2VudGlsZSI6MjIuOTUsInRvdGFsVGVzdHMiOjY2LCJ0ZXN0c1Bhc3NlZCI6NjZ9fV19 -->

# 1557. Minimum Number of Vertices to Reach All Nodes

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/submissions/2220027971/) | 62 ms (beats 14.08%) | 48.2 MB (beats 22.95%) | 66/66 | 2026-12-18 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        inDegreeMap = defaultdict(int)
        ans = []

        for edge in edges:
            inDegreeMap[edge[1]] += 1
            inDegreeMap[edge[0]] += 0
        
        for node in inDegreeMap:
            if inDegreeMap[node] == 0:
                ans.append(node)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
