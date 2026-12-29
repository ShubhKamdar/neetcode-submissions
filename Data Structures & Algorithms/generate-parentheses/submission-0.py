class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        subset = []
        def dfs(openc,closec):
            if openc == closec ==n:
                result.append("".join(subset))
                return 
            if openc<n:
                subset.append("(")
                dfs(openc+1,closec)
                subset.pop()
            if closec<openc:
                subset.append(")")
                dfs(openc,closec+1)
                subset.pop()
        dfs(0,0)
        return result
