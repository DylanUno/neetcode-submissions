# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        result = []

        def dfs(node):
            # TODO 1: if node is None, add "N" to result and return
            if node is None:
                result.append("N")
                return

            # TODO 2: add str(node.val) to result
            result.append(str(node.val))

            # TODO 3: call dfs on the left child
            dfs(node.left)

            # TODO 4: call dfs on the right child
            dfs(node.right)

        dfs(root)
        return ",".join(result)

        
 
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = data.split(",")
        self.i = 0

        def dfs():
            # TODO 1: if values[self.i] is "N", move i forward and return None
            if values[self.i] == "N":
                self.i += 1
                return None

            # TODO 2: make a new TreeNode with int(values[self.i])
            node = TreeNode(int(values[self.i]))

            # TODO 3: move i forward by 1
            self.i += 1

            # TODO 4: node.left = dfs()
            node.left = dfs()

            # TODO 5: node.right = dfs()
            node.right = dfs()

            # TODO 6: return node
            return node

        return dfs()
