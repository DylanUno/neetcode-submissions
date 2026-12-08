# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def check(self, node: Optional[TreeNode], low, high) -> bool:
        if node is None:
            return True

        if not (node.val > low and node.val < high):
            return False

        return self.check(node.left, low, node.val) and self.check(node.right, node.val, high)


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
       
        return self.check(root, float("-inf"), float("inf"))

        