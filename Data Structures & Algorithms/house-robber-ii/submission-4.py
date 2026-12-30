class Solution:
    def rob(self, nums: List[int]) -> int:
        #Recursion
        # n = len(nums)

        # if n == 1:
        #     return nums[0]

        # def dfs(i, end):
        #     if i > end:
        #         return 0
        #     rob = nums[i] + dfs(i+2,end)
        #     skip = dfs(i+1, end)

        #     return max(rob,skip)
        # first = dfs(0,n-2)
        # second = dfs(1,n-1)

        # return max(first,second)

        #Memoization
        # n = len(nums)
        # if n == 1:
        #     return nums[0]
        # def helper(start,end):
        #     memo = {}
        #     def dfs(i):
        #         if i > end:
        #             return 0
        #         if i in memo :
        #             return memo[i]        
        #         rob = nums[i] + dfs(i+2)
        #         skip = dfs(i+1)
        #         memo[i] = max(rob,skip)
        #         return memo[i]
        #     return dfs(start)
        # first = helper(0,n-2)
        # second = helper(1,n-1)

        # return max(first,second)


        #Tabulation
        # n = len(nums)
        # if n == 1:
        #     return nums[0]
        # def helper(start, end):
        #     dp = [0] * (n+2)

        #     for i in range(end, start-1, -1):
        #         rob = nums[i] + dp[i+2]
        #         skip = dp[i+1]
        #         dp[i] = max(rob, skip)
        #     return dp[start]

        # first = helper(0, n-2)
        # second = helper(1, n-1)
        # return max(first, second)



        #Space Optimization
        n = len(nums)

        if n == 1:
            return nums[0]

        def helper(start, end):
            prev1 = 0
            prev2 = 0

            for i in range(start, end+1):
                rob = nums[i] + prev2
                skip = prev1

                curr = max(rob, skip)

                prev2 = prev1
                prev1 = curr

            return prev1

        first = helper(0, n-2)
        second = helper(1, n-1)

        return max(first, second)





        
