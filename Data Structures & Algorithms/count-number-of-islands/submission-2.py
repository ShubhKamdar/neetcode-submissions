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
        # rows = len(grid)
        # columns = len(grid[0])

        # count = 0

        # def dfs(r,c):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= columns or 
        #         grid[r][c] == '0'):
        #         return
        #     grid[r][c] = '0'

        #     dfs(r-1,c)
        #     dfs(r+1,c)
        #     dfs(r,c-1)
        #     dfs(r,c+1)
        # for r in range(rows):
        #     for c in range(columns):
        #         if grid[r][c] == '1' :
        #             count += 1
        #             dfs(r,c)
        # return count




        #BFS
        rows = len(grid)
        columns = len(grid[0])
        count = 0

        directions = [
            [-1,0],
            [1,0],
            [0,-1],
            [0,1]
        ]

        def bfs(r,c):
            queue = deque([(r,c)])
            while queue:
                row, column = queue.popleft()
                for dr, dc in directions:
                    nr = row + dr
                    nc = column + dc
                    if (0 <= nr < rows and 
                        0 <= nc < columns and
                        grid[nr][nc] == '1'):
                        grid[nr][nc] = '0'
                        queue.append((nr,nc))

        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == '1':
                    bfs(r,c)
                    count += 1
        return count



