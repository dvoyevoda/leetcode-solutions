<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYmluYXJ5LXRyZWUtcmlnaHQtc2lkZS12aWV3IiwicHJvYmxlbSI6eyJ0aXRsZSI6IkJpbmFyeSBUcmVlIFJpZ2h0IFNpZGUgVmlldyIsImZyb250ZW5kSWQiOiIxOTkiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxMjY5MDE5NCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTA4VDIxOjI4OjA3LjYwN1oiLCJzdGF0cyI6eyJydW50aW1lIjoiMCBtcyIsIm1lbW9yeSI6IjE5IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6OTcsInRvdGFsVGVzdHMiOjIxNywidGVzdHNQYXNzZWQiOjIxN319XX0= -->

# 199. Binary Tree Right Side View

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/binary-tree-right-side-view/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/binary-tree-right-side-view/submissions/2212690194/) | 0 ms (beats 100%) | 19 MB (beats 97%) | 217/217 | 2026-12-08 |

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
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        queue = deque([root])
        ans = []
        while queue:
            len_current_level = len(queue)
            if queue[-1]:
                ans.append(queue[-1].val)

            for _ in range(len_current_level):
                node = queue.popleft()

                if node:
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
        return ans
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
