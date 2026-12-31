class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Very complex + Topological Sort DFS
        # graph = {}

        # for i in range(numCourses):
        #     graph[i] = []

        # for course, prereq in prerequisites:
        #     graph[course].append(prereq)

        # visiting = set()
        # completed = set()

        # def dfs(course):

        #     if course in visiting:
        #         return False

        #     if course in completed:
        #         return True

        #     visiting.add(course)

        #     for prereq in graph[course]:
        #         if not dfs(prereq):
        #             return False

        #     visiting.remove(course)
        #     completed.add(course)

        #     return True

        # for course in range(numCourses):
        #     if not dfs(course):
        #         return False

        # return True




        #BFS + Kahns Algo - Topological Sort
        graph = {}
        indegree = [0]*numCourses

        for i in range(numCourses):
            graph[i]=[]
        for course,pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1
        queue =deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        completed = 0
        while queue:
            course = queue.popleft()
            completed +=1

            for neighbor in graph[course]:
                indegree[neighbor] -=1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        return completed == numCourses
        