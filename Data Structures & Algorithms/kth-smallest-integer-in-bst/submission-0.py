# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def dfs(self, root: Optional[TreeNode], k: int):
        if root is None:
            return
        
        self.dfs(root.left, k)

        self.visit += 1

        if self.visit == k:
            self.answer = root.val
            return
        
        self.dfs(root.right, k)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.visit = 0
        self.answer = 0
        self.dfs(root, k)
        return self.answer
        