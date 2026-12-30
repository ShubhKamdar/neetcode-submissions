class Solution:
    def countBits(self, n: int) -> List[int]:
        #Self-Try
        # result = []
        # for i in range(0,n+1):
        #     count = 0
        #     while i:
        #         count += 1 & i
        #         i = i >>1
        #     result.append(count)
        # return result

        #DP/Tabulation
        dp = [0]*(n+1)
        for i in range(1,n+1):
            dp[i] = dp[i>>1] + (i&1)
        return dp