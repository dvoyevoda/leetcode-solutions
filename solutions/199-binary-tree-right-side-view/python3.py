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