# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestValue(self, root: TreeNode | None, target: float) -> int:

        def dfs(root, target, closest):
            if not root:
                return closest
            
            if abs(root.val - target) < abs(closest - target):
                closest = root.val
            elif abs(root.val - target) == abs(closest - target):
                closest = min(root.val, closest)
            
            if target < root.val:
                closest = dfs(root.left, target, closest)
            if target > root.val:
                closest = dfs(root.right,target, closest)

            return closest
        
        return dfs(root, target, root.val)


                