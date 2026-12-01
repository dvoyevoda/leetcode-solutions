<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG93ZXN0LWNvbW1vbi1hbmNlc3Rvci1vZi1hLWJpbmFyeS1zZWFyY2gtdHJlZSIsInByb2JsZW0iOnsidGl0bGUiOiJMb3dlc3QgQ29tbW9uIEFuY2VzdG9yIG9mIGEgQmluYXJ5IFNlYXJjaCBUcmVlIiwiZnJvbnRlbmRJZCI6IjIzNSIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjA2ODc5MDA2IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMDFUMDQ6MzQ6MzcuNDYzWiIsInN0YXRzIjp7InJ1bnRpbWUiOiI2NiBtcyIsIm1lbW9yeSI6IjIxLjggTUIiLCJydW50aW1lUGVyY2VudGlsZSI6NjEuNzUsIm1lbW9yeVBlcmNlbnRpbGUiOjg1LjExLCJ0b3RhbFRlc3RzIjozMSwidGVzdHNQYXNzZWQiOjMxfX1dfQ== -->

# 235. Lowest Common Ancestor of a Binary Search Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/submissions/2206879006/) | 66 ms (beats 61.75%) | 21.8 MB (beats 85.11%) | 31/31 | 2026-12-01 |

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
        if (p.val < root.val and q.val < root.val):
            return self.lowestCommonAncestor(root.left, p, q)
        if (p.val > root.val and q.val > root.val):
            return self.lowestCommonAncestor(root.right, p , q)
        return root
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
