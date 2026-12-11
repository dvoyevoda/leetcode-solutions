<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZGVlcGVzdC1sZWF2ZXMtc3VtIiwicHJvYmxlbSI6eyJ0aXRsZSI6IkRlZXBlc3QgTGVhdmVzIFN1bSIsImZyb250ZW5kSWQiOiIxMzAyIiwiZGlmZmljdWx0eSI6Ik1lZGl1bSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMTUwNDU1NzYiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0xMVQyMzoxNDoyMy4yMDVaIiwic3RhdHMiOnsicnVudGltZSI6IjE0IG1zIiwibWVtb3J5IjoiMjIuNSBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo2Ni44NCwibWVtb3J5UGVyY2VudGlsZSI6Ni45MiwidG90YWxUZXN0cyI6MzksInRlc3RzUGFzc2VkIjozOX19XX0= -->

# 1302. Deepest Leaves Sum

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/deepest-leaves-sum/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/deepest-leaves-sum/submissions/2215045576/) | 14 ms (beats 66.84%) | 22.5 MB (beats 6.92%) | 39/39 | 2026-12-11 |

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
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        queue = deque([root])

        total = 0

        while queue:

            is_final_level = True
            
            curr_length = len(queue)

            for node in queue:
                if node.right or node.left:
                    is_final_level = False

            if is_final_level:
                for node in queue:
                    total += node.val

            for _ in range(curr_length):
                node = queue.popleft()

                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)

        return total
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
