class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        # DFS Again starting from the boundaries and going in, we wont reach places that we cannot access from the boundary
        # rows = len(board)
        # cols = len(board[0])

        # def dfs(r, c):
        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= cols or
        #         board[r][c] != "O"):
        #         return

        #     board[r][c] = "T"

        #     dfs(r-1, c)
        #     dfs(r+1, c)
        #     dfs(r, c-1)
        #     dfs(r, c+1)

        # for c in range(cols):
        #     dfs(0, c)
        #     dfs(rows-1, c)

        # for r in range(rows):
        #     dfs(r, 0)
        #     dfs(r, cols-1)

        # for r in range(rows):
        #     for c in range(cols):
        #         if board[r][c] == "O":
        #             board[r][c] = "X"

        #         elif board[r][c] == "T":
        #             board[r][c] = "O"




        #BFS but we need multi-source as before
        rows = len(board)
        cols = len(board[0])

        queue = deque()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def add(r, c):
            if board[r][c] == "O":
                board[r][c] = "T"
                queue.append((r, c))

        # Top and bottom boundaries
        for c in range(cols):
            add(0, c)
            add(rows-1, c)

        # Left and right boundaries
        for r in range(rows):
            add(r, 0)
            add(r, cols-1)

        # BFS
        while queue:
            row, col = queue.popleft()

            for dr, dc in directions:
                nr = row + dr
                nc = col + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] == "O"):

                    board[nr][nc] = "T"
                    queue.append((nr, nc))

        # Capture surrounded regions and restore safe cells
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"

                elif board[r][c] == "T":
                    board[r][c] = "O"


    