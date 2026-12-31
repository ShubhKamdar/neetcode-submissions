class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        #Prims Algo because we connect every vertex, avoid cycles and minimize costs
        n = len(points)
        graph = {}

        for i in range(n):
            graph[i] = []

        for i in range(n):

            x1, y1 = points[i]

            for j in range(i + 1, n):

                x2, y2 = points[j]

                weight = abs(x1 - x2) + abs(y1 - y2)

                graph[i].append((j, weight))
                graph[j].append((i, weight))

        visited = set()
        heap = [(0, 0)]
        result = 0

        while len(visited) < n:

            weight, node = heapq.heappop(heap)

            if node in visited:
                continue

            visited.add(node)
            result += weight

            for neighbor, edgeWeight in graph[node]:

                if neighbor not in visited:

                    heapq.heappush(heap, (edgeWeight, neighbor))

        return result
