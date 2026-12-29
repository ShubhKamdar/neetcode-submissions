
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        subset = []

        def isPalindrome(left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def dfs(start):
            if start == len(s):
                result.append(subset.copy())
                return

            for i in range(start, len(s)):
                if not isPalindrome(start, i):
                    continue

                subset.append(s[start:i+1])
                dfs(i+1)
                subset.pop()

        dfs(0)
        return result
