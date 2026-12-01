<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2FtZS10cmVlIiwicHJvYmxlbSI6eyJ0aXRsZSI6IlNhbWUgVHJlZSIsImZyb250ZW5kSWQiOiIxMDAiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMDY4NjIyNDUiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0wMVQwNDowNDoxOC42ODRaIiwic3RhdHMiOnsicnVudGltZSI6IjAgbXMiLCJtZW1vcnkiOiIxOS4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjEwMCwibWVtb3J5UGVyY2VudGlsZSI6NzMuMDcsInRvdGFsVGVzdHMiOjY4LCJ0ZXN0c1Bhc3NlZCI6Njh9fV19 -->

# 100. Same Tree

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/same-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/same-tree/submissions/2206862245/) | 0 ms (beats 100%) | 19.2 MB (beats 73.07%) | 68/68 | 2026-12-01 |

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
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p and not q:
                return False
        if q and not p:
                return False
        if q == None and p == None:
            return True
        if p and q and p.val != q.val:
            return False
        
        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        return left and right
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
