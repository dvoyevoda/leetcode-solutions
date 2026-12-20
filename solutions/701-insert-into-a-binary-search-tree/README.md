<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiaW5zZXJ0LWludG8tYS1iaW5hcnktc2VhcmNoLXRyZWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiSW5zZXJ0IGludG8gYSBCaW5hcnkgU2VhcmNoIFRyZWUiLCJmcm9udGVuZElkIjoiNzAxIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTUwNjQ1ODUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xMlQwMTowOTo0NC4yNDBaIiwic3RhdHMiOnsicnVudGltZSI6IjIgbXMiLCJtZW1vcnkiOiIyMS4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjQ2LjI3LCJtZW1vcnlQZXJjZW50aWxlIjoxOS4wNiwidG90YWxUZXN0cyI6MzYsInRlc3RzUGFzc2VkIjozNn19XX0= -->

# 701. Insert into a Binary Search Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/insert-into-a-binary-search-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/insert-into-a-binary-search-tree/submissions/2215064585/) | 2 ms (beats 46.27%) | 21.1 MB (beats 19.06%) | 36/36 | 2026-12-12 |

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
        if not root.left and val < root.val:
            root.left = TreeNode(val)
        if not root.right and val > root.val:
            root.right = TreeNode(val)
        
        if val < root.val:
            self.insertIntoBST(root.left, val)
        if val > root.val:
            self.insertIntoBST(root.right, val)
        return root


```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
