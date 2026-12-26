"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        nodes = {}
        q = deque()

        if node is not None:
            q.append(node)
        else:
            return None

        while q:
            n = q.popleft()
                
            if n in nodes:
                target = nodes[n]
            else:
                target = Node(n.val)
                nodes[n] = target
            
            for neighbor in n.neighbors:
                if neighbor in nodes:
                    target_neighbor = nodes[neighbor]
                else:
                    target_neighbor = Node(neighbor.val)
                    nodes[neighbor] = target_neighbor
                    q.append(neighbor)
                    
                target.neighbors.append(target_neighbor)
        
        return nodes[node]