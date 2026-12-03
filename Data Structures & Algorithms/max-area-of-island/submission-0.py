class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        directions = [[1,0],[-1, 0],[0,1],[0,-1]]
        maxArea = 0

        def dfs(r, c, area):
            if not 0 <= r < rows or not 0 <= c < cols or grid[r][c] != 1:
                return 0
            
            grid[r][c] = 0
            total = 0
            for direction in directions:
                row, col = direction

                total += dfs(r + row, c + col, area)

            return 1 + total
        
        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    count = dfs(i, j, 1)
                    maxArea = max(count, maxArea)

        return maxArea