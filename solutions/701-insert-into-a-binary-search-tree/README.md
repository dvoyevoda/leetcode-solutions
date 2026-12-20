<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW5zZXJ0LWludG8tYS1iaW5hcnktc2VhcmNoLXRyZWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiSW5zZXJ0IGludG8gYSBCaW5hcnkgU2VhcmNoIFRyZWUiLCJmcm9udGVuZElkIjoiNzAxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTUwNjQxMjQiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xMlQwMTowNzoxNC45MTRaIiwic3RhdHMiOnsicnVudGltZSI6IjEgbXMiLCJtZW1vcnkiOiIyMS4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjc5LjAzLCJtZW1vcnlQZXJjZW50aWxlIjo0Ny4wMiwidG90YWxUZXN0cyI6MzYsInRlc3RzUGFzc2VkIjozNn19XX0= -->

# 701. Insert into a Binary Search Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/insert-into-a-binary-search-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/insert-into-a-binary-search-tree/submissions/2215064124/) | 1 ms (beats 79.03%) | 21.1 MB (beats 47.02%) | 36/36 | 2026-12-12 |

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
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root:
            return TreeNode(val)
        def dfs(root, val):

            if not root:
                return
            if not root.left and val < root.val:
                root.left = TreeNode(val)
            if not root.right and val > root.val:
                root.right = TreeNode(val)
            
            if val < root.val:
                dfs(root.left, val)
            if val > root.val:
                dfs(root.right, val)

        dfs(root, val)
        return root

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
