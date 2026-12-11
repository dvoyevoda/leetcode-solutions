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