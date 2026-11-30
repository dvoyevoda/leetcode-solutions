<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiY291bnQtZ29vZC1ub2Rlcy1pbi1iaW5hcnktdHJlZSIsInByb2JsZW0iOnsidGl0bGUiOiJDb3VudCBHb29kIE5vZGVzIGluIEJpbmFyeSBUcmVlIiwiZnJvbnRlbmRJZCI6IjE0NDgiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIwNjEzMDk5MCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTExLTMwVDAyOjExOjI5LjQwOFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMTM3IG1zIiwibWVtb3J5IjoiMzEuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjozMy4wNiwibWVtb3J5UGVyY2VudGlsZSI6NzcuOCwidG90YWxUZXN0cyI6NjMsInRlc3RzUGFzc2VkIjo2M319XX0= -->

# 1448. Count Good Nodes in Binary Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/count-good-nodes-in-binary-tree/submissions/2206130990/) | 137 ms (beats 33.06%) | 31.8 MB (beats 77.8%) | 63/63 | 2026-11-30 |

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
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, max_so_far):
            current_node_count = 0
            if not node:
                return 0
            
            if node.val >= max_so_far:
                current_node_count += 1
                max_so_far = node.val
        
            left = dfs(node.left, max_so_far)
            right = dfs(node.right, max_so_far)

            return current_node_count + left + right
        
        return dfs(root, root.val)
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
