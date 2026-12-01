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
            if left:
                return left
            return right
        return dfs(root, 1)
