<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibWluaW11bS1kZXB0aC1vZi1iaW5hcnktdHJlZSIsInByb2JsZW0iOnsidGl0bGUiOiJNaW5pbXVtIERlcHRoIG9mIEJpbmFyeSBUcmVlIiwiZnJvbnRlbmRJZCI6IjExMSIsImRpZmZpY3VsdHkiOiJFYXN5IiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxMTEyMTE1OCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTA3VDAyOjE4OjEzLjM1NFoiLCJzdGF0cyI6eyJydW50aW1lIjoiODEgbXMiLCJtZW1vcnkiOiI0NC42IE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjE1LjUxLCJtZW1vcnlQZXJjZW50aWxlIjo2NC4wMywidG90YWxUZXN0cyI6NTMsInRlc3RzUGFzc2VkIjo1M319XX0= -->

# 111. Minimum Depth of Binary Tree

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/minimum-depth-of-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/minimum-depth-of-binary-tree/submissions/2211121158/) | 81 ms (beats 15.51%) | 44.6 MB (beats 64.03%) | 53/53 | 2026-12-07 |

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
    def minDepth(self, root: TreeNode | None) -> int:
        def dfs(root, count):
            if not root:
                return 0
            if not root.left and not root.right:
                return count
            count += 1

            left = dfs(root.left, count)
            right = dfs(root.right, count)
            if left and right:
                return min(left, right)
            return left or right
        return dfs(root, 1)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
