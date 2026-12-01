# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def maxDepth(root):
            nonlocal diameter

            if not root:
                return 0

            left = maxDepth(root.left)
            right = maxDepth(root.right)

            diameter = max(left + right, diameter)

            return max(left, right) + 1

        maxDepth(root)

        return diameter


