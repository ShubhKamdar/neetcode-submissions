class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {}
        distance = {}
        for i in range(1,n+1):
            graph[i] = []
            distance[i] = float('inf')
        
        for u,v,w in times:
            graph[u].append((v,w))
        
        distance[k] = 0

        heap = [(0,k)]

        while heap:
            dist,node = heapq.heappop(heap)
            if dist > distance[node]:
                continue
            for neighbor, weight in graph[node]:
                newdist = dist + weight
                if newdist < distance[neighbor]:
                    distance[neighbor] = newdist
                    heapq.heappush(heap,(newdist, neighbor))
        result = max(distance.values())
        if result == float('inf'):
            return -1
        return result

