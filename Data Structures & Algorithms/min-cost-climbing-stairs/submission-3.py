class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #Normal recursion
        # def dfs(i):
        #     if i >= len(cost):
        #         return 0
        #     return cost[i] + min(dfs(i+1), dfs(i+2))
        # return min(dfs(0), dfs(1))
        

        #Memoization
        # memo = {}
        # def dfs(i):
        #     if i >=len(cost):
        #         return 0
        #     if i in memo:
        #         return memo[i]
        #     memo[i] = cost[i] +min(dfs(i+1), dfs(i+2))

        #     return memo[i]
        # return min(dfs(0), dfs(1))


        #Tabulation
        # n = len(cost)
        # dp = [0] * (n+2)
        # for i in range(n-1,-1,-1):
        #     dp[i] = cost[i] + min(dp[i+1],dp[i+2])
        # return min(dp[0],dp[1])


        #Space Optimization
        next1 = 0
        next2 = 0

        for i in range(len(cost)-1,-1,-1):
            curr = cost[i] + min(next1,next2)
            next2 = next1
            next1 = curr
        return min(next1,next2)