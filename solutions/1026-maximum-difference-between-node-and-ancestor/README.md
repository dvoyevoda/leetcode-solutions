<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4aW11bS1kaWZmZXJlbmNlLWJldHdlZW4tbm9kZS1hbmQtYW5jZXN0b3IiLCJwcm9ibGVtIjp7InRpdGxlIjoiTWF4aW11bSBEaWZmZXJlbmNlIEJldHdlZW4gTm9kZSBhbmQgQW5jZXN0b3IiLCJmcm9udGVuZElkIjoiMTAyNiIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjA3MzI3MjkzIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMDFUMTY6MzM6MzQuMDk0WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjAuNyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4My42MywibWVtb3J5UGVyY2VudGlsZSI6NjguNzYsInRvdGFsVGVzdHMiOjMwLCJ0ZXN0c1Bhc3NlZCI6MzB9fV19 -->

# 1026. Maximum Difference Between Node and Ancestor

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/submissions/2207327293/) | 1 ms (beats 83.63%) | 20.7 MB (beats 68.76%) | 30/30 | 2026-12-01 |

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
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        def dfs(root, min_val, max_val):
            if not root:
                return abs(max_val - min_val)

            min_val = min(min_val, root.val)
            max_val = max(max_val, root.val)
            
            left = dfs(root.left, min_val, max_val)
            right = dfs(root.right, min_val, max_val)

            return max(right, left)

        return dfs(root, root.val, root.val)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
