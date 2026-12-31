class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}
        tickets.sort(reverse = True)

        for src, dst in tickets:
            if src not in graph:
                graph[src] = []
            graph[src].append(dst)
        result = []
        def dfs(airport):
            while airport in graph and graph[airport]:
                neighbor = graph[airport].pop()
                dfs(neighbor)
            result.append(airport)
        dfs('JFK')
        return result[::-1]