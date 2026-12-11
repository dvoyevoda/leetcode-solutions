# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        level = 0
        result = []
        queue = deque([root])

        if not root:
            return []

        while queue:

            len_level = len(queue)
            level_values = []

            if level % 2 == 0:
                for node in reversed(queue):
                    level_values.append(node.val)
            else:
                for node in queue:
                    level_values.append(node.val)

            for _ in range(len_level):

                node = queue.popleft()

                if node.right:
                    queue.append(node.right)
                if node.left:
                    queue.append(node.left)

            level += 1
            result.append(level_values)
        return result