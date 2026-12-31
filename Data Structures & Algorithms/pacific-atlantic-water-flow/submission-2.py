class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Ultra complex DFS, the goal is to create all the pathways to water first and then keep on appending those coords to a set
        # rows = len(heights)
        # cols = len(heights[0])

        # pacific = set()
        # atlantic = set()

        # def dfs(r, c, visited, prevHeight):

        #     if (r < 0 or r >= rows or
        #         c < 0 or c >= cols or
        #         (r, c) in visited or
        #         heights[r][c] < prevHeight):
        #         return

        #     visited.add((r, c))

        #     dfs(r-1, c, visited, heights[r][c])
        #     dfs(r+1, c, visited, heights[r][c])
        #     dfs(r, c-1, visited, heights[r][c])
        #     dfs(r, c+1, visited, heights[r][c])

        # # Top and bottom boundaries
        # for c in range(cols):
        #     dfs(0, c, pacific, heights[0][c])
        #     dfs(rows-1, c, atlantic, heights[rows-1][c])

        # # Left and right boundaries
        # for r in range(rows):
        #     dfs(r, 0, pacific, heights[r][0])
        #     dfs(r, cols-1, atlantic, heights[r][cols-1])

        # result = []

        # for r in range(rows):
        #     for c in range(cols):
        #         if (r, c) in pacific and (r, c) in atlantic:
        #             result.append([r, c])

        # return result







        #BFS  - Same concept
        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for r in range(rows):
            pacific.add((r, 0))
            atlantic.add((r, cols-1))

        for c in range(cols):
            pacific.add((0, c))
            atlantic.add((rows-1, c))

        def bfs(visited):
            queue = deque(visited)

            while queue:
                row, col = queue.popleft()

                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        (nr, nc) not in visited and
                        heights[nr][nc] >= heights[row][col]):

                        visited.add((nr, nc))
                        queue.append((nr, nc))

        bfs(pacific)
        bfs(atlantic)

        result = []

        for r, c in pacific & atlantic:
            result.append([r, c])

        return result