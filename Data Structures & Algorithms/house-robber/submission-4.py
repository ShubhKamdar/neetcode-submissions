class Solution:
    def rob(self, nums: List[int]) -> int:
        # def dfs(i):
        #     if i >=len(nums):
        #         return 0
        #     rob = nums[i] + dfs(i+2)
        #     skip = dfs(i+1)
        #     return max(rob,skip)
        # return dfs(0)


        #Memoization
        # memo = {}
        # def dfs(i):
        #     if i >= len(nums):
        #         return 0

        #     if i in memo:
        #         return memo[i]
            
        #     rob = nums[i] + dfs(i+2)
        #     skip = dfs(i+1)
            
        #     memo[i] = max(rob,skip)

        #     return memo[i]
        # return dfs(0)

        
        #Tabulation
        # n = len(nums)
        # dp = [0] * (n+2)

        # for i in range(n-1,-1,-1):
        #     rob = nums[i] + dp[i+2]
        #     skip = dp[i+1]
        #     dp[i] = max(rob,skip)
        # return dp[0]



        #Space Optimization
        next1 = 0
        next2 = 0

        for i in range(len(nums)-1,-1,-1):
            rob = nums[i] + next2
            skip = next1

            curr = max(rob,skip)

            next2 = next1
            next1 = curr
        return next1











