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