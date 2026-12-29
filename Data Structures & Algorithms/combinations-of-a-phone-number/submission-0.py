
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result = []
        subset = []

        mapping = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        if not digits:
            return []

        def dfs(i):
            if i == len(digits):
                result.append("".join(subset))
                return

            for letter in mapping[digits[i]]:
                subset.append(letter)
                dfs(i+1)
                subset.pop()

        dfs(0)
        return result
