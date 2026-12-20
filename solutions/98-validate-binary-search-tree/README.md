<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidmFsaWRhdGUtYmluYXJ5LXNlYXJjaC10cmVlIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlZhbGlkYXRlIEJpbmFyeSBTZWFyY2ggVHJlZSIsImZyb250ZW5kSWQiOiI5OCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjE1MDYxNzMyIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTJUMDA6NTM6MTUuNjIyWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjAuOSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2NS43MiwibWVtb3J5UGVyY2VudGlsZSI6NDkuNDEsInRvdGFsVGVzdHMiOjg3LCJ0ZXN0c1Bhc3NlZCI6ODd9fV19 -->

# 98. Validate Binary Search Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/validate-binary-search-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/validate-binary-search-tree/submissions/2215061732/) | 1 ms (beats 65.72%) | 20.9 MB (beats 49.41%) | 87/87 | 2026-12-12 |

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
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(root, low, high):
            if not root:
                return True
            if not (low < root.val < high):
                return False
            
            left = dfs(root.left, low, root.val)
            right = dfs(root.right, root.val, high)

            return left and right
        return dfs(root, -inf, inf)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
