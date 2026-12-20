<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY2xvc2VzdC1iaW5hcnktc2VhcmNoLXRyZWUtdmFsdWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiQ2xvc2VzdCBCaW5hcnkgU2VhcmNoIFRyZWUgVmFsdWUiLCJmcm9udGVuZElkIjoiMjcwIiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjE2MzYyOTg5IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTNUMTg6MTA6NTcuNzcxWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMjAuNyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjg4LjIsInRvdGFsVGVzdHMiOjY2LCJ0ZXN0c1Bhc3NlZCI6NjZ9fV19 -->

# 270. Closest Binary Search Tree Value

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/closest-binary-search-tree-value/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/closest-binary-search-tree-value/submissions/2216362989/) | 0 ms (beats 100%) | 20.7 MB (beats 88.2%) | 66/66 | 2026-12-13 |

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
    def closestValue(self, root: TreeNode | None, target: float) -> int:

        def dfs(root, target, closest):
            if not root:
                return closest
            
            if abs(root.val - target) < abs(closest - target):
                closest = root.val
            elif abs(root.val - target) == abs(closest - target):
                closest = min(root.val, closest)
            
            if target < root.val:
                closest = dfs(root.left, target, closest)
            if target > root.val:
                closest = dfs(root.right,target, closest)

            return closest
        
        return dfs(root, target, root.val)


                
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
