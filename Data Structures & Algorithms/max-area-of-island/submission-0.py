class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxarea = 0
        rows = len(grid)
        columns = len(grid[0])
        def dfs(r,c):
            nonlocal area,maxarea
            if (r<0 or r >= rows or
                c<0 or c >= columns or
                grid[r][c] == 0):
                    return
            area += 1
            maxarea = max(area,maxarea)
            grid[r][c] = 0
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == 1:
                    area = 0
                    dfs(r,c)
        return maxarea