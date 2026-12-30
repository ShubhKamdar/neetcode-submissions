class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #My Try on DFS
        # maxarea = 0
        # rows = len(grid)
        # columns = len(grid[0])
        # def dfs(r,c):
        #     nonlocal area,maxarea
        #     if (r<0 or r >= rows or
        #         c<0 or c >= columns or
        #         grid[r][c] == 0):
        #             return
        #     area += 1
        #     maxarea = max(area,maxarea)
        #     grid[r][c] = 0
        #     dfs(r-1,c)
        #     dfs(r+1,c)
        #     dfs(r,c-1)
        #     dfs(r,c+1)
        # for r in range(rows):
        #     for c in range(columns):
        #         if grid[r][c] == 1:
        #             area = 0
        #             dfs(r,c)
        # return maxarea



        #Better without using nonlocal in DFS
        # maxarea = 0
        # rows = len(grid)
        # columns = len(grid[0])

        # def dfs(r, c):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= columns or
        #         grid[r][c] == 0):
        #         return 0

        #     grid[r][c] = 0

        #     up = dfs(r-1, c)
        #     down = dfs(r+1, c)
        #     left = dfs(r, c-1)
        #     right = dfs(r, c+1)

        #     return 1 + up + down + left + right

        # for r in range(rows):
        #     for c in range(columns):
        #         if grid[r][c] == 1:
        #             area = dfs(r, c)
        #             maxarea = max(area, maxarea)

        # return maxarea



        #With BFS
        rows = len(grid)
        cols = len(grid[0])
        maxarea = 0

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def bfs(r, c):
            queue = deque([(r, c)])
            grid[r][c] = 0
            area = 0

            while queue:
                row, col = queue.popleft()
                area += 1

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        grid[nr][nc] == 1):

                        grid[nr][nc] = 0
                        queue.append((nr, nc))

            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxarea = max(maxarea, bfs(r, c))

        return maxarea