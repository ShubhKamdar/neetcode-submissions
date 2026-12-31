class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = {}
        indegree = {}

        # Initialize every unique character
        for word in words:
            for char in word:
                graph[char] = set()
                indegree[char] = 0

        # Construct the graph
        for i in range(len(words) - 1):

            w1 = words[i]
            w2 = words[i + 1]

            minLen = min(len(w1), len(w2))

            # Invalid prefix
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):

                if w1[j] != w2[j]:

                    if w2[j] not in graph[w1[j]]:

                        graph[w1[j]].add(w2[j])
                        indegree[w2[j]] += 1

                    break

        # Kahn's algorithm
        queue = deque()

        for char in indegree:
            if indegree[char] == 0:
                queue.append(char)

        result = []

        while queue:

            char = queue.popleft()
            result.append(char)

            for neighbor in graph[char]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Cycle detection
        if len(result) != len(graph):
            return ""

        return "".join(result)