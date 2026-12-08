# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        queue = deque([root])
        ans = []

        while queue:
            nodes_in_level = len(queue)
            largest_val = -inf
            for _ in range(nodes_in_level):
                node = queue.popleft()

                if node:
                    largest_val = max(largest_val, node.val)
                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
            ans.append(largest_val)

        return ans
