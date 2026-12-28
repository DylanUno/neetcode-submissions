class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights) - 1
        cols = len(heights[0]) - 1
        pacific = set()
        atlantic = set()

        def lookHigh(r: int, c: int, array: List, val: int) -> None:
            if (
                r < 0 or r > rows or
                c < 0 or c > cols or
                (r, c) in array
            ):
                return
            
            if heights[r][c] < val:
                return
            
            array.add((r,c))

            lookHigh(r + 1, c, array, heights[r][c])
            lookHigh(r - 1, c, array, heights[r][c])
            lookHigh(r, c + 1, array, heights[r][c])
            lookHigh(r, c - 1, array, heights[r][c])

        # pacific rows 0
        for c in range(cols + 1):
            lookHigh(0, c, pacific, heights[0][c])

        # pacific cols 0
        for r in range(rows + 1):
            lookHigh(r, 0, pacific, heights[r][0])

        # atlantic rows
        for c in range(cols + 1):
            lookHigh(rows, c, atlantic, heights[rows][c])

        # atlantic cols
        for r in range(rows + 1):
            lookHigh(r, cols, atlantic, heights[r][cols])

        
        intersect = pacific & atlantic
        return [list(coord) for coord in intersect]



        