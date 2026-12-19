<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiYWxsLW5vZGVzLWRpc3RhbmNlLWstaW4tYmluYXJ5LXRyZWUiLCJwcm9ibGVtIjp7InRpdGxlIjoiQWxsIE5vZGVzIERpc3RhbmNlIEsgaW4gQmluYXJ5IFRyZWUiLCJmcm9udGVuZElkIjoiODYzIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjAxMjc3NzYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xOVQwMDo1OTowNS44NThaIiwic3RhdHMiOnsicnVudGltZSI6IjUxIG1zIiwibWVtb3J5IjoiMTkuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1Ni42NSwibWVtb3J5UGVyY2VudGlsZSI6NDQuOTUsInRvdGFsVGVzdHMiOjU3LCJ0ZXN0c1Bhc3NlZCI6NTd9fV19 -->

# 863. All Nodes Distance K in Binary Tree

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/submissions/2220127776/) | 51 ms (beats 56.65%) | 19.8 MB (beats 44.95%) | 57/57 | 2026-12-19 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        def dfs(node, parent):
            if not node:
                return
            
            node.parent = parent
            dfs(node.left, node)
            dfs(node.right, node)

        dfs(root, None)

        queue = deque([target])
        seen = {target}
        distance = 0

        while queue and distance < k:
            current_length = len(queue)
            for _ in range(current_length):
                node = queue.popleft()
                for neighbor in [node.left, node.right, node.parent]:
                    if neighbor and neighbor not in seen:
                        seen.add(neighbor)
                        queue.append(neighbor)
            distance += 1

        return [node.val for node in queue]
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
