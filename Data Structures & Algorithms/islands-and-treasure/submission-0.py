class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #BFS first
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647

        queue = deque()

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Add all treasures to the queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c))

        # Multi-source BFS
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
        