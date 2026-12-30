class Solution:
    def longestPalindrome(self, s: str) -> str:
        #Memoization
        # memo = {}
        # start = 0
        # maxLen = 0

        # def dfs(left, right):
        #     if left >= right:
        #         return True

        #     if (left, right) in memo:
        #         return memo[(left, right)]

        #     memo[(left, right)] = (
        #         s[left] == s[right]
        #         and dfs(left+1, right-1)
        #     )

        #     return memo[(left, right)]

        # for i in range(len(s)):
        #     for j in range(i, len(s)):
        #         if dfs(i, j):
        #             if j-i+1 > maxLen:
        #                 start = i
        #                 maxLen = j-i+1

        # return s[start:start+maxLen]  

        #Tabulation
        n = len(s)
        dp = []

        for i in range(n):
            dp.append([False] * n)

        start = 0
        maxLen = 0

        for i in range(n-1, -1, -1):
            for j in range(i, n):

                if s[i] == s[j]:
                    if j-i <= 1 or dp[i+1][j-1]:
                        dp[i][j] = True

                        if j-i+1 > maxLen:
                            start = i
                            maxLen = j-i+1

        return s[start:start+maxLen]     