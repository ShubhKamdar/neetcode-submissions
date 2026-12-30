class Solution:
    def countSubstrings(self, s: str) -> int:
        #Recursion
        # count = 0

        # def dfs(left, right):
        #     if left >= right:
        #         return True

        #     if s[left] != s[right]:
        #         return False

        #     return dfs(left+1, right-1)

        # for i in range(len(s)):
        #     for j in range(i, len(s)):
        #         if dfs(i, j):
        #             count += 1

        # return count


        #Memoization
        # memo = {}
        # count = 0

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
        #             count += 1

        # return count


        #Tabulation
        # n = len(s)
        # count = 0
        # dp = []

        # for i in range(n):
        #     dp.append([False] * n)

        # for i in range(n-1, -1, -1):
        #     for j in range(i, n):

        #         if s[i] == s[j]:
        #             if j-i <= 1 or dp[i+1][j-1]:
        #                 dp[i][j] = True
        #                 count += 1

        # return count



        #Expand around Center
        count = 0

        def expand(left, right):
            nonlocal count

            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1

                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)       # Odd length
            expand(i, i+1)     # Even length

        return count








