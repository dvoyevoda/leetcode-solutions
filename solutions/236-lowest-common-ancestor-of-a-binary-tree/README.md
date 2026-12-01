<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG93ZXN0LWNvbW1vbi1hbmNlc3Rvci1vZi1hLWJpbmFyeS10cmVlIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikxvd2VzdCBDb21tb24gQW5jZXN0b3Igb2YgYSBCaW5hcnkgVHJlZSIsImZyb250ZW5kSWQiOiIyMzYiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIwNjg5MTE4MCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTAxVDA0OjU0OjI1LjYzN1oiLCJzdGF0cyI6eyJydW50aW1lIjoiMTQwIG1zIiwibWVtb3J5IjoiNTAuNyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1OS4xMSwibWVtb3J5UGVyY2VudGlsZSI6MjcuNTcsInRvdGFsVGVzdHMiOjMzLCJ0ZXN0c1Bhc3NlZCI6MzN9fV19 -->

# 236. Lowest Common Ancestor of a Binary Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/submissions/2206891180/) | 140 ms (beats 59.11%) | 50.7 MB (beats 27.57%) | 33/33 | 2026-12-01 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q:
            return root
            
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left or right
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
