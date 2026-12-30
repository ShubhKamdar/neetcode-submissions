class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #DFS
        # rows = len(grid)
        # columns = len(grid[0])

        # visited = set()
        # count = 0

        # def dfs(r,c):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= columns or 
        #         grid[r][c] == '0' or 
        #         (r,c) in visited):
        #         return
        #     visited.add((r,c))

        #     dfs(r-1,c)
        #     dfs(r+1,c)
        #     dfs(r,c-1)
        #     dfs(r,c+1)
        
        # for r in range(rows):
        #     for c in range(columns):
        #         if grid[r][c] == "1" and (r,c) not in visited:
        #             count +=1
        #             dfs(r,c)
        # return count






        #DFS with island sinking
        rows = len(grid)
        columns = len(grid[0])

        count = 0

        def dfs(r,c):
            if (r < 0 or r >= rows or
                c < 0 or c >= columns or 
                grid[r][c] == '0'):
                return
            grid[r][c] = '0'

            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == '1' :
                    count += 1
                    dfs(r,c)
        return count
            
        