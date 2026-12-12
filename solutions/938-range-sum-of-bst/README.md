<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmFuZ2Utc3VtLW9mLWJzdCIsInByb2JsZW0iOnsidGl0bGUiOiJSYW5nZSBTdW0gb2YgQlNUIiwiZnJvbnRlbmRJZCI6IjkzOCIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxNTA1MjY0NiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTEyVDAwOjAwOjI1LjA1NVoiLCJzdGF0cyI6eyJydW50aW1lIjoiMiBtcyIsIm1lbW9yeSI6IjI2LjEgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NzIuMzksIm1lbW9yeVBlcmNlbnRpbGUiOjY2LjI3LCJ0b3RhbFRlc3RzIjo0MSwidGVzdHNQYXNzZWQiOjQxfX1dfQ== -->

# 938. Range Sum of BST

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/range-sum-of-bst/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/range-sum-of-bst/submissions/2215052646/) | 2 ms (beats 72.39%) | 26.1 MB (beats 66.27%) | 41/41 | 2026-12-12 |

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
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        def dfs(root):
            if not root:
                return 0

            if root.val >= low and root.val <= high:
                return root.val + dfs(root.left) + dfs(root.right)
            
            if root.val < low:
                return dfs(root.right)
           
            return dfs(root.left)
        
        return dfs(root)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
