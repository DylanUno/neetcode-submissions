class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0

        rows = len(grid)
        cols = len(grid[0])

        def markIsland(r: int, c: int):
            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                grid[r][c] != "1"
            ):
                return

            if grid[r][c] == "1":
                grid[r][c] = "#"
            
            markIsland(r + 1, c)
            markIsland(r - 1, c)
            markIsland(r, c + 1)
            markIsland(r, c - 1)
            

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    markIsland(r, c)
                    islands += 1
        
        return islands
        