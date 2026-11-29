<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWF4aW11bS1kZXB0aC1vZi1iaW5hcnktdHJlZSIsInByb2JsZW0iOnsidGl0bGUiOiJNYXhpbXVtIERlcHRoIG9mIEJpbmFyeSBUcmVlIiwiZnJvbnRlbmRJZCI6IjEwNCIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIwNTQzMDk5NCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTExLTI5VDAwOjI3OjM0LjI0NVoiLCJzdGF0cyI6eyJydW50aW1lIjoiNSBtcyIsIm1lbW9yeSI6IjIyLjYgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MjQuMDUsIm1lbW9yeVBlcmNlbnRpbGUiOjEzLjM4LCJ0b3RhbFRlc3RzIjo0MCwidGVzdHNQYXNzZWQiOjQwfX1dfQ== -->

# 104. Maximum Depth of Binary Tree

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/maximum-depth-of-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/maximum-depth-of-binary-tree/submissions/2205430994/) | 5 ms (beats 24.05%) | 22.6 MB (beats 13.38%) | 40/40 | 2026-11-29 |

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
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)
        return max(left, right) + 1
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
