class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Kahn's algorithm
        # graph = {}
        # indegree = {}
        # for word in words:
        #     for char in word:
        #         graph[char] = set()
        #         indegree[char] = 0

        # for i in range(len(words) - 1):

        #     w1 = words[i]
        #     w2 = words[i + 1]

        #     minLen = min(len(w1), len(w2))

        #     if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
        #         return ""

        #     for j in range(minLen):

        #         if w1[j] != w2[j]:

        #             if w2[j] not in graph[w1[j]]:

        #                 graph[w1[j]].add(w2[j])
        #                 indegree[w2[j]] += 1

        #             break

        # queue = deque()

        # for char in indegree:
        #     if indegree[char] == 0:
        #         queue.append(char)

        # result = []

        # while queue:

        #     char = queue.popleft()
        #     result.append(char)

        #     for neighbor in graph[char]:

        #         indegree[neighbor] -= 1

        #         if indegree[neighbor] == 0:
        #             queue.append(neighbor)

        # if len(result) != len(graph):
        #     return ""

        # return "".join(result)










        #DFS+TOPO SORT
        graph = {}

        for word in words:
            for char in word:
                graph[char] = set()

        # Construct the graph
        for i in range(len(words) - 1):

            w1 = words[i]
            w2 = words[i + 1]

            minLen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):

                if w1[j] != w2[j]:

                    graph[w1[j]].add(w2[j])

                    break

        visiting = set()
        completed = set()
        result = []

        def dfs(char):

            if char in visiting:
                return False

            if char in completed:
                return True

            visiting.add(char)

            for neighbor in graph[char]:

                if not dfs(neighbor):
                    return False

            visiting.remove(char)
            completed.add(char)

            result.append(char)

            return True

        for char in graph:

            if not dfs(char):
                return ""

        return "".join(result[::-1])