from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = [[] for _ in range(n)]

        for node1, node2 in edges:
            adj[node1].append(node2)
            adj[node2].append(node1)

        visited = set()

        def dfs(node: int) -> None:
            visited.add(node)
            for nxt in adj[node]:
                if nxt not in visited:
                    dfs(nxt)
        
        dfs(0)

        if len(visited) != n:
            return False
            
        return True
                


        
        