<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmluYXJ5LXRyZWUtemlnemFnLWxldmVsLW9yZGVyLXRyYXZlcnNhbCIsInByb2JsZW0iOnsidGl0bGUiOiJCaW5hcnkgVHJlZSBaaWd6YWcgTGV2ZWwgT3JkZXIgVHJhdmVyc2FsIiwiZnJvbnRlbmRJZCI6IjEwMyIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjE1MDQ3OTU4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTFUMjM6Mjk6NDQuMTEyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjQ4LjYzLCJ0b3RhbFRlc3RzIjozMywidGVzdHNQYXNzZWQiOjMzfX1dfQ== -->

# 103. Binary Tree Zigzag Level Order Traversal

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/submissions/2215047958/) | 0 ms (beats 100%) | 19.3 MB (beats 48.63%) | 33/33 | 2026-12-11 |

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
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        level = 0
        result = []
        queue = deque([root])

        if not root:
            return []

        while queue:

            len_level = len(queue)
            level_values = []

            for node in queue:
                level_values.append(node.val)

            if level % 2 == 0:
                level_values.reverse()

            for _ in range(len_level):

                node = queue.popleft()

                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)

            level += 1
            result.append(level_values)
        return result
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
