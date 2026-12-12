<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1hYnNvbHV0ZS1kaWZmZXJlbmNlLWluLWJzdCIsInByb2JsZW0iOnsidGl0bGUiOiJNaW5pbXVtIEFic29sdXRlIERpZmZlcmVuY2UgaW4gQlNUIiwiZnJvbnRlbmRJZCI6IjUzMCIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxNTA1NTk2MiIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTEyVDAwOjIwOjM3LjU5MFoiLCJzdGF0cyI6eyJydW50aW1lIjoiNSBtcyIsIm1lbW9yeSI6IjIwLjkgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6MTguNjgsIm1lbW9yeVBlcmNlbnRpbGUiOjE1LjgxLCJ0b3RhbFRlc3RzIjoxOTAsInRlc3RzUGFzc2VkIjoxOTB9fV19 -->

# 530. Minimum Absolute Difference in BST

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-absolute-difference-in-bst/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-absolute-difference-in-bst/submissions/2215055962/) | 5 ms (beats 18.68%) | 20.9 MB (beats 15.81%) | 190/190 | 2026-12-12 |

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
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        def dfs(root):
            if not root:
                return None

            dfs(root.left)

            values.append(root.val)

            dfs(root.right)
        values = []
        dfs(root)
        ans = float("inf")
        for i in range(1, len(values)):
            ans = min(ans, values[i] - values[i-1])

        return ans
        
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
