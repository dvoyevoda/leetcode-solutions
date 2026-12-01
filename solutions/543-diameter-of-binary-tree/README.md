<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGlhbWV0ZXItb2YtYmluYXJ5LXRyZWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiRGlhbWV0ZXIgb2YgQmluYXJ5IFRyZWUiLCJmcm9udGVuZElkIjoiNTQzIiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjA3MzQ3NzM3IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMDFUMTY6NTc6NDcuMzQxWiIsInN0YXRzIjp7InJ1bnRpbWUiOiI0IG1zIiwibWVtb3J5IjoiMjIuMSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo4MC4wNCwibWVtb3J5UGVyY2VudGlsZSI6MzcuMSwidG90YWxUZXN0cyI6MTA2LCJ0ZXN0c1Bhc3NlZCI6MTA2fX1dfQ== -->

# 543. Diameter of Binary Tree

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/diameter-of-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/diameter-of-binary-tree/submissions/2207347737/) | 4 ms (beats 80.04%) | 22.1 MB (beats 37.1%) | 106/106 | 2026-12-01 |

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
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def maxDepth(root):
            nonlocal diameter

            if not root:
                return 0

            left = maxDepth(root.left)
            right = maxDepth(root.right)

            diameter = max(left + right, diameter)

            return max(left, right) + 1

        maxDepth(root)

        return diameter


```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
