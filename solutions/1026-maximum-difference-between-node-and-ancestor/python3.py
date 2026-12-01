# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        def dfs(root, min_val, max_val):
            if not root:
                return abs(max_val - min_val)

            min_val = min(min_val, root.val)
            max_val = max(max_val, root.val)
            
            left = dfs(root.left, min_val, max_val)
            right = dfs(root.right, min_val, max_val)

            return max(right, left)

        return dfs(root, root.val, root.val)
