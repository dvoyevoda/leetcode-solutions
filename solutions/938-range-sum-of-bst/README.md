<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmFuZ2Utc3VtLW9mLWJzdCIsInByb2JsZW0iOnsidGl0bGUiOiJSYW5nZSBTdW0gb2YgQlNUIiwiZnJvbnRlbmRJZCI6IjkzOCIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxNTA1MjI2OSIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTExVDIzOjU4OjAwLjIwNFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTkgbXMiLCJtZW1vcnkiOiIyNi4xIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjIzLjUxLCJtZW1vcnlQZXJjZW50aWxlIjo4NS4wMSwidG90YWxUZXN0cyI6NDEsInRlc3RzUGFzc2VkIjo0MX19XX0= -->

# 938. Range Sum of BST

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/range-sum-of-bst/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/range-sum-of-bst/submissions/2215052269/) | 19 ms (beats 23.51%) | 26.1 MB (beats 85.01%) | 41/41 | 2026-12-11 |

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
            
            return dfs(root.left) + dfs(root.right)
        
        return dfs(root)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
