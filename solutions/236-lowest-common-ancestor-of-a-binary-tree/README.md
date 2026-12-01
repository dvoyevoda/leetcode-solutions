<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG93ZXN0LWNvbW1vbi1hbmNlc3Rvci1vZi1hLWJpbmFyeS10cmVlIiwicHJvYmxlbSI6eyJ0aXRsZSI6Ikxvd2VzdCBDb21tb24gQW5jZXN0b3Igb2YgYSBCaW5hcnkgVHJlZSIsImZyb250ZW5kSWQiOiIyMzYiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIwNjg5MDA0MyIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTAxVDA0OjUyOjQyLjg0MloiLCJzdGF0cyI6eyJydW50aW1lIjoiMTU5IG1zIiwibWVtb3J5IjoiNTAuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4Ljc1LCJtZW1vcnlQZXJjZW50aWxlIjo3Mi42MSwidG90YWxUZXN0cyI6MzMsInRlc3RzUGFzc2VkIjozM319XX0= -->

# 236. Lowest Common Ancestor of a Binary Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/submissions/2206890043/) | 159 ms (beats 8.75%) | 50.3 MB (beats 72.61%) | 33/33 | 2026-12-01 |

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
        if not root:
            return None
        if root == q:
            return q
        if root == p:
            return p
            
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if not left and not right:
            return None
        if left and not right:
            return left
        if not left and right:
            return right
        if left and right:
            return root
        return None
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
