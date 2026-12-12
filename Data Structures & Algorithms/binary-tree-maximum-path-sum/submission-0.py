# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum_helper(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        # Use 0 if a side is negative (skip that side)
        maxLeft = max(self.maxPathSum_helper(root.left), 0)
        maxRight = max(self.maxPathSum_helper(root.right), 0)

        # Path that turns at this node: can use both sides
        self.maxPath = max(self.maxPath, root.val + maxLeft + maxRight)

        # Path that goes up to the parent: only one side
        return root.val + max(maxLeft, maxRight)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.maxPath = float("-inf")
        self.maxPathSum_helper(root)
        return self.maxPath
        