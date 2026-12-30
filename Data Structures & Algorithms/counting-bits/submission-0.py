class Solution:
    def countBits(self, n: int) -> List[int]:
        result = []
        for i in range(0,n+1):
            count = 0
            while i:
                count += 1 & i
                i = i >>1
            result.append(count)
        return result