class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #Doing Multi-Source BFS first
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647

        queue = deque()

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))

        while queue:
            row, col = queue.popleft()

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] == INF):

                    grid[nr][nc] = grid[row][col] + 1

                    queue.append((nr, nc))



        #DFS - Failed because too big
        # rows = len(grid)
        # cols = len(grid[0])

        # def dfs(r, c, distance):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= cols or
        #         grid[r][c] < distance):
        #         return

        #     grid[r][c] = distance

        #     dfs(r-1, c, distance+1)
        #     dfs(r+1, c, distance+1)
        #     dfs(r, c-1, distance+1)
        #     dfs(r, c+1, distance+1)

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 0:
        #             dfs(r, c, 0)

        


        #Improved DFS - still unable to solve this because of time
        # rows = len(grid)
        # cols = len(grid[0])

        # def dfs(r, c, distance):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= cols or
        #         grid[r][c] <= distance):
        #         return

        #     grid[r][c] = distance

        #     dfs(r-1, c, distance+1)
        #     dfs(r+1, c, distance+1)
        #     dfs(r, c-1, distance+1)
        #     dfs(r, c+1, distance+1)

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 0:
        #             dfs(r-1, c, 1)
        #             dfs(r+1, c, 1)
        #             dfs(r, c-1, 1)
        #             dfs(r, c+1, 1)



















        