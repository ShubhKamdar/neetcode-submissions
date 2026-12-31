class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Very complex DFS
        graph = {}

        for i in range(numCourses):
            graph[i] = []

        for course, prereq in prerequisites:
            graph[course].append(prereq)

        visiting = set()
        completed = set()

        def dfs(course):

            if course in visiting:
                return False

            if course in completed:
                return True

            visiting.add(course)

            for prereq in graph[course]:
                if not dfs(prereq):
                    return False

            visiting.remove(course)
            completed.add(course)

            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
        