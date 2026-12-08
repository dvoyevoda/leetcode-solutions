<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC1sYXJnZXN0LXZhbHVlLWluLWVhY2gtdHJlZS1yb3ciLCJwcm9ibGVtIjp7InRpdGxlIjoiRmluZCBMYXJnZXN0IFZhbHVlIGluIEVhY2ggVHJlZSBSb3ciLCJmcm9udGVuZElkIjoiNTE1IiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTI2OTIwOTUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0wOFQyMTozNTozNi4wMDdaIiwic3RhdHMiOnsicnVudGltZSI6IjEgbXMiLCJtZW1vcnkiOiIyMS4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjc5LjA4LCJtZW1vcnlQZXJjZW50aWxlIjo2LjQ4LCJ0b3RhbFRlc3RzIjo3OCwidGVzdHNQYXNzZWQiOjc4fX1dfQ== -->

# 515. Find Largest Value in Each Tree Row

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-largest-value-in-each-tree-row/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-largest-value-in-each-tree-row/submissions/2212692095/) | 1 ms (beats 79.08%) | 21.1 MB (beats 6.48%) | 78/78 | 2026-12-08 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        queue = deque([root])
        ans = []

        while queue:
            nodes_in_level = len(queue)
            largest_val = -inf
            for _ in range(nodes_in_level):
                node = queue.popleft()

                if node:
                    largest_val = max(largest_val, node.val)
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
            ans.append(largest_val)

        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
