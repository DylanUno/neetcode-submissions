from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        visited = set()
        component = 0

        for node1, node2 in edges:
            adj[node1].append(node2)
            adj[node2].append(node1)

        def dfs(node: int) -> None:
            visited.add(node)
            for nxt in adj[node]:
                if nxt not in visited:
                    dfs(nxt)
        
        for node in range(n):
            if node not in visited:
                component += 1
                dfs(node)
        
        return component



        