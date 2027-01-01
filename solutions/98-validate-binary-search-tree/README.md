<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoidmFsaWRhdGUtYmluYXJ5LXNlYXJjaC10cmVlIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlZhbGlkYXRlIEJpbmFyeSBTZWFyY2ggVHJlZSIsImZyb250ZW5kSWQiOiI5OCIsImRpZmZpY3VsdHkiOiJNZWRpdW0iLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjI5Nzg0MjkzIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjctMDEtMDFUMjA6MTk6NDUuNzgxWiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjEuMyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2Ni4xNywibWVtb3J5UGVyY2VudGlsZSI6NS4xOSwidG90YWxUZXN0cyI6ODcsInRlc3RzUGFzc2VkIjo4N319XX0= -->

# 98. Validate Binary Search Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/validate-binary-search-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/validate-binary-search-tree/submissions/2229784293/) | 1 ms (beats 66.17%) | 21.3 MB (beats 5.19%) | 87/87 | 2027-01-01 |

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
        def dfs(node, low, high):
            if not node:
                return True
            if node.val <= low or node.val >= high:
                return False

            left = dfs(node.left, low, node.val)
            right = dfs(node.right, node.val, high)

            return left and right

        return dfs(root, -inf, inf)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
