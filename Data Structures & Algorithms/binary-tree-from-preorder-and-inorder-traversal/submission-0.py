# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Save the position of each number in inorder
        position = {}
        for i, value in enumerate(inorder):
            position[value] = i

        # Which number in preorder is the next root?
        self.pre_index = 0

        def build(start, end):
            # No numbers left in this part
            if start > end:
                return None

            # Take the next root from preorder
            root_value = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(root_value)
            mid = position[root_value]

            root.left = build(start, mid - 1)
            root.right = build(mid + 1, end)
            return root

        # Start with the whole list
        return build(0, len(inorder) - 1)