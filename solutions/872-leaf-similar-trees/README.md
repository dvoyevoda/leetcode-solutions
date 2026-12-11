<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibGVhZi1zaW1pbGFyLXRyZWVzIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkxlYWYtU2ltaWxhciBUcmVlcyIsImZyb250ZW5kSWQiOiI4NzIiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTUwNDk2MDgiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xMVQyMzo0MDoyNC4xMzdaIiwic3RhdHMiOnsicnVudGltZSI6IjEgbXMiLCJtZW1vcnkiOiIxOS4zIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjE0LjQxLCJtZW1vcnlQZXJjZW50aWxlIjoxNS4zNywidG90YWxUZXN0cyI6NDgsInRlc3RzUGFzc2VkIjo0OH19XX0= -->

# 872. Leaf-Similar Trees

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/leaf-similar-trees/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/leaf-similar-trees/submissions/2215049608/) | 1 ms (beats 14.41%) | 19.3 MB (beats 15.37%) | 48/48 | 2026-12-11 |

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
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:

        def dfs(root, leaves):
            if not root:
                return
            
            if not root.left and not root.right:
                leaves.append(root.val)

            dfs(root.left, leaves)
            dfs(root.right, leaves)
            return leaves
        
        return dfs(root1,[]) == dfs(root2,[])
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
